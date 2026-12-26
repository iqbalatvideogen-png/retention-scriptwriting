#!/usr/bin/env python3
"""Lint a narration script (script/script.md) for retention and human-voice problems.

Checks: beat ids, runtime vs target at a WPM, banned AI-cliche phrases, sentence length
(max, variety, monotone runs), numbers per sentence, rhetorical-question density, hook
length, first hook sentence landing within 3.5 s, CTA placement, numeric claims without a ledger
comment (<!-- L12 -->) and beats without a visual-brief comment (<!-- VB: ... -->, with --require-vb).

Usage:
  python3 script_lint.py script/script.md --wpm 155 --target-min 10
  python3 script_lint.py script/script.md --format short --target-sec 45 --json
"""
import argparse
import json
import re
import statistics
import sys
from pathlib import Path

BANNED = [
    "in today's video", "in this video, we will", "in this video we will", "welcome back to the channel",
    "have you ever wondered", "since the dawn of time", "throughout history, humans have", "buckle up",
    "grab a coffee", "without further ado", "let's dive in", "let's dive deep", "deep dive",
    "in conclusion", "to sum up", "in summary", "and that's a wrap", "like and subscribe",
    "smash that like", "delve", "tapestry", "testament to", "navigate the complexities",
    "navigating the landscape", "in the realm of", "ever-evolving", "ever-changing landscape",
    "game-changer", "game changer", "game-changing", "unlock the secrets", "unlock the power", "unleash",
    "embark on a journey", "a symphony of", "multifaceted", "paradigm shift", "seamlessly",
    "pivotal role", "plays a crucial role", "it's important to note", "it is important to note",
    "it is worth noting", "it's worth noting", "intricate dance", "delicate balance", "serves as a beacon",
    "shed light on", "at the end of the day", "you won't believe", "mind-blowing", "very unique",
]
PATTERNS = [
    (r"\b(it'?s|is|isn'?t|was|wasn'?t) not just\b[^.?!]{0,60}[,.;]\s*(it'?s|it is|but)\b", "'not just X, it's Y' construction"),
    (r"\bisn'?t just\b[^.?!]{0,60}\.\s*it'?s\b", "'isn't just X. It's Y' construction"),
    (r"\bhere'?s the (thing|kicker|catch)\b", "filler suspense ('here's the thing')"),
    (r"\bbut here'?s where it gets\b", "filler suspense"),
    (r"\bwhether you'?re an? [^,]{1,40} or an?\b", "generic 'whether you're A or B' padding"),
    (r"\?\s*the answer\?", "'The answer?' formula"),
]
CTA_WORDS = re.compile(r"\b(subscribe|like this video|hit the bell|comment below|link in the description)\b", re.I)
BEAT_RE = re.compile(r"^\s*\[(B\d{2,3}[a-z]?)\]\s*(.*)$")
PAUSE_RE = re.compile(r"\[pause\s*([\d.]+)\s*s\]", re.I)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
NUM_RE = re.compile(r"\b\d[\d,.]*\b|\b(percent|million|billion|thousand|hundred)\b", re.I)
GENRE_WPM = {"explainer": 155, "documentary": 138, "news": 160, "math": 140, "science": 148,
             "history": 142, "tutorial": 150, "shorts": 180}


def parse_beats(text):
    beats, cur = [], None
    for line in text.splitlines():
        m = BEAT_RE.match(line)
        if m:
            cur = {"id": m.group(1), "title": m.group(2).strip(), "raw": ""}
            beats.append(cur)
            continue
        if line.startswith("#"):
            cur = None if line.startswith("## ") else cur
            continue
        if cur is not None:
            cur["raw"] += line + "\n"
    return beats


def sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[.!?])\s+(?=[\"'A-Z0-9\[])", text)
    return [p.strip() for p in parts if re.search(r"[A-Za-z0-9]", p)]


def words(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-.,%]*", s)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script", type=Path)
    ap.add_argument("--wpm", type=float, help="words per minute (default from --genre)")
    ap.add_argument("--genre", default="explainer", choices=sorted(GENRE_WPM))
    ap.add_argument("--format", default="long", choices=["long", "short"])
    ap.add_argument("--target-min", type=float, help="target runtime in minutes")
    ap.add_argument("--target-sec", type=float, help="target runtime in seconds")
    ap.add_argument("--extra", type=Path, help="file with extra banned phrases, one per line")
    ap.add_argument("--json", action="store_true", help="print machine-readable JSON")
    ap.add_argument("--require-vb", action="store_true",
                    help="warn for every beat without a <!-- VB: one-sentence visual brief --> comment")
    a = ap.parse_args()

    if a.format == "short" and a.genre == "explainer" and a.wpm is None:
        a.genre = "shorts"
    wpm = a.wpm or GENRE_WPM[a.genre]
    target = a.target_sec if a.target_sec else (a.target_min * 60 if a.target_min else None)
    banned = list(BANNED)
    if a.extra and a.extra.exists():
        banned += [l.strip().lower() for l in a.extra.read_text().splitlines() if l.strip()]

    raw = a.script.read_text(encoding="utf-8")
    beats = parse_beats(raw)
    issues = []

    def add(level, where, msg):
        issues.append({"level": level, "where": where, "msg": msg})

    if not beats:
        add("FAIL", "file", "no beat ids found; each paragraph must start with [B01], [B02], ...")
    # beat id sequence
    nums = []
    for b in beats:
        n = int(re.match(r"B(\d+)", b["id"]).group(1))
        nums.append(n)
    seen = set()
    for b in beats:
        if b["id"] in seen:
            add("FAIL", b["id"], "duplicate beat id")
        seen.add(b["id"])
    for x, y in zip(nums, nums[1:]):
        if y < x or y > x + 1:
            add("WARN", f"B{y:02d}", f"beat ids not sequential ({x} -> {y})")

    all_lens, total_words, pause_s, q_count = [], 0, 0.0, 0
    per_beat = []
    cta_beats = []
    for i, b in enumerate(beats):
        body = b["raw"]
        has_ledger = bool(re.search(r"<!--\s*L\d+", body))
        if a.require_vb and not re.search(r"<!--\s*VB:", body):
            add("WARN", b["id"], "no visual brief comment (<!-- VB: The viewer sees ... -->)")
        pause_s += sum(float(p) for p in PAUSE_RE.findall(body))
        clean = PAUSE_RE.sub(" ", COMMENT_RE.sub(" ", body))
        sents = sentences(clean)
        wc = sum(len(words(s)) for s in sents)
        total_words += wc
        per_beat.append({"id": b["id"], "words": wc, "sec": round(wc / wpm * 60, 1)})
        low = clean.lower()
        for ph in banned:
            if ph in low:
                add("FAIL", b["id"], f"banned phrase: '{ph}'")
        for pat, why in PATTERNS:
            if re.search(pat, clean, re.I):
                add("FAIL", b["id"], f"cliche pattern: {why}")
        if CTA_WORDS.search(clean):
            cta_beats.append(i)
        for s in sents:
            n = len(words(s))
            all_lens.append(n)
            if n > 30:
                add("FAIL", b["id"], f"sentence of {n} words (max 30): '{s[:60]}...'")
            if len(NUM_RE.findall(s)) > 2:
                add("WARN", b["id"], f"several numbers in one sentence: '{s[:60]}...'")
            if s.endswith("?"):
                q_count += 1
            if re.search(r"\d", s) and not has_ledger:
                add("WARN", b["id"], f"numeric claim without ledger comment: '{s[:50]}...'")
        lens = [len(words(s)) for s in sents]
        for j in range(len(lens) - 2):
            trio = lens[j:j + 3]
            if max(trio) - min(trio) <= 3 and min(trio) >= 8:
                add("WARN", b["id"], f"three similar-length sentences in a row ({trio})")
                break
        if a.format == "long" and (wc > 140):
            add("WARN", b["id"], f"beat has {wc} words (>140); split into a/b beats")

    if beats:
        hook_wc = per_beat[0]["words"]
        limit = 45 if a.format == "long" else 22
        if hook_wc > limit:
            add("FAIL", beats[0]["id"], f"hook has {hook_wc} words (max {limit})")
        first_sents = sentences(PAUSE_RE.sub(" ", COMMENT_RE.sub(" ", beats[0]["raw"])))
        if first_sents:
            n1 = len(words(first_sents[0]))
            max1 = max(6, round(3.5 * wpm / 60))
            if n1 > max1:
                add("WARN", beats[0]["id"],
                    f"first hook sentence has {n1} words (~{n1 / wpm * 60:.1f}s); land the idea within 3.5 s (<= {max1} words)")
        first12 = " ".join(words(COMMENT_RE.sub(" ", beats[0]["raw"]))[:12]).lower()
        if re.search(r"\b(welcome|hey guys|hi everyone|my name is|this channel)\b", first12):
            add("FAIL", beats[0]["id"], "hook opens with a greeting or channel intro")
    for ci in cta_beats:
        if ci < len(beats) - 2:
            add("WARN", beats[ci]["id"], "CTA language before the payoff/close beats")

    est = total_words / wpm * 60 + pause_s + 0.5 * max(0, len(beats) - 1)
    minutes = est / 60
    if minutes > 0 and q_count / max(minutes, 0.5) > 1.5:
        add("WARN", "file", f"{q_count} questions in {minutes:.1f} min (max ~1 rhetorical question per minute)")
    sd = statistics.pstdev(all_lens) if len(all_lens) > 1 else 0.0
    short_share = sum(1 for n in all_lens if n <= 6) / len(all_lens) if all_lens else 0
    sd_min = 5 if a.format == "long" else 3
    if all_lens and sd < sd_min:
        add("WARN", "file", f"sentence-length std dev {sd:.1f} words (< {sd_min}): rhythm is monotone")
    if all_lens and short_share < 0.15:
        add("WARN", "file", f"only {short_share:.0%} short sentences (<= 6 words); aim for 25-35%")
    if target:
        dev = (est - target) / target
        if abs(dev) > 0.15:
            add("FAIL", "file", f"runtime {est:.0f}s vs target {target:.0f}s ({dev:+.0%})")
        elif abs(dev) > 0.08:
            add("WARN", "file", f"runtime {est:.0f}s vs target {target:.0f}s ({dev:+.0%})")

    report = {
        "script": str(a.script), "wpm": wpm, "beats": len(beats), "words": total_words,
        "estimated_sec": round(est, 1), "target_sec": target,
        "sentence_len_mean": round(statistics.mean(all_lens), 1) if all_lens else 0,
        "sentence_len_sd": round(sd, 1), "short_sentence_share": round(short_share, 2),
        "per_beat": per_beat, "issues": issues,
        "result": "FAIL" if any(i["level"] == "FAIL" for i in issues) else ("WARN" if issues else "PASS"),
    }
    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{report['result']}  {total_words} words, {len(beats)} beats, ~{est/60:.1f} min at {wpm:.0f} WPM"
              + (f" (target {target/60:.1f} min)" if target else ""))
        print(f"sentence length mean {report['sentence_len_mean']} sd {report['sentence_len_sd']}, "
              f"short share {short_share:.0%}")
        for b in per_beat:
            print(f"  {b['id']:<6}{b['words']:>5} w {b['sec']:>6.1f} s")
        for i in issues:
            print(f"{i['level']:<5} {i['where']:<6} {i['msg']}")
    sys.exit(1 if report["result"] == "FAIL" else 0)


if __name__ == "__main__":
    main()
