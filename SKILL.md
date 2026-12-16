---
name: retention-scriptwriting
description: >-
  Writes human-sounding, high-retention narration scripts for YouTube videos and Shorts from an approved
  outline: cold-open hooks, open loops, rhythm, signposting, payoffs and an honest CTA, with beat ids [B01]
  that link script to voice and storyboard. Lints drafts for AI cliches, sentence-length monotony and
  runtime against WPM targets (explainer 150-165, documentary 130-145, Shorts 170-190). Use when the user
  says "write the script", "voiceover script", "narration", "make it more engaging", "improve retention",
  "better hook", "punch up this script", "it sounds like AI", "Shorts script", "60-second script",
  "8-15 minute script" or "rewrite in my voice".
---

# Retention Scriptwriting

Turns an approved outline into a narration script that sounds like one specific person talking, keeps the viewer asking "and then?", and never says anything the research ledger cannot support. The output is `script/script.md` with one paragraph per beat id, ready for `voiceover-direction`.

## When to use

- An outline exists (`story/outline.md`) and the next step is words someone will speak.
- A draft exists but sounds generic, drags, or loses viewers early (retention graph dips in the first 30 s).
- A long video needs a Shorts cut-down script (30-60 s) built from the same research.

## When not to use

- No topic or research yet: use `topic-discovery`, then `deep-topic-research` and `story-architecture` first.
- Claims are unverified: run `source-verification` before writing lines that depend on them.
- You need on-screen text-only motion (no narration): use `kinetic-typography-style`.
- You need delivery and emotion for a finished script: that is `voiceover-direction`.
- Titles, thumbnail and description: `youtube-publishing-kit`.

## Inputs

Read from the project folder. Ask once, in one batched message, only for what is missing.

| Input | Source | If missing, ask |
|---|---|---|
| Format and target length | `brief.md` | "Long (8-15 min) or Short (30-60 s)? Target runtime?" |
| Genre / pacing class | `brief.md` | "Explainer, documentary, news, math, tutorial?" (sets WPM) |
| Narrator persona | `brief.md` voice choice | "Who is talking? Your own voice or an ElevenLabs narrator? First person or 'we'?" |
| Outline with beats | `story/outline.md` | Stop and hand off to `story-architecture`. |
| Verified claims | `research/ledger.md` | Stop and hand off to `source-verification`. |
| Channel voice samples | 1-2 past scripts or video links | Optional. Use them to copy cadence, not wording. |

## Workflow

1. **Load the contract.** Read `brief.md`, `story/outline.md`, `research/ledger.md`. List every claim you plan to use with its ledger row. Any claim with status other than `verified` is either cut or phrased as uncertain ("estimates range from...").
2. **Set the budget.** Words = runtime_min x WPM. Explainer 155 WPM, documentary 138, news 160, math 140, technical tutorial 150, Shorts 180. Example: 10 min explainer = about 1,550 words. Split the budget across beats in `templates/script.md` before writing a single sentence.
3. **Write three hooks.** Use three different formulas from `references/hook-formulas.md`. Each hook is <= 45 words for long form (about 15-18 s) and <= 22 words for Shorts (about 7 s). Each names a concrete thing on screen. **Gate 1: user picks one hook.** Record in `brief.md` under `## Decisions`.
4. **Draft the spine.** Write each beat as one paragraph headed by its id: `[B01] Hook`, `[B02] Stakes`, ... Every beat must do one job: raise a question, answer one, or raise the stakes. Plant open loops on a ladder (below).
5. **Rhythm pass.** Read aloud at target speed. Vary sentence length: target a mix of short (<= 6 words), medium (7-16) and long (17-28). No sentence over 30 words. Never three sentences of similar length in a row.
6. **Human pass.** Remove every phrase in `references/banned-phrases.md`. Replace abstractions with a specific noun, number or image. Add one moment of personality per 90 s (an aside, an admission, a small joke) that fits the persona.
7. **Fact pass.** Every number, date, name and quote maps to a ledger row. Mark each sentence carrying a claim with a trailing comment `<!-- L12 -->` (ledger row). Comments are stripped before TTS.
8. **Lint.** Run `python3 scripts/script_lint.py script/script.md --wpm 155 --target-min 10`. Fix every FAIL; justify or fix WARNs.
9. **Table read.** Produce a 60-90 s excerpt (hook + first beat) as plain text for the user to read aloud or hear as a scratch track. **Gate 2: script approval.** Script approval is not approval of visuals or voice.
10. **Hand off.** Write the final `script/script.md`. Tell `voiceover-direction` the persona, genre and any lines that must land (the twist, the payoff).

## Method

### Structure: the retention spine (long form, 8-15 min)

| Beat role | Share of runtime | Job | Example timing at 10 min |
|---|---|---|---|
| Cold open hook | 3% | Show the strange thing. Ask the question. No intro, no name. | 0:00-0:18 |
| Stakes + promise | 4% | Why it matters to this viewer. What they will know by the end. | 0:18-0:42 |
| Context (minimum viable) | 10% | Only the background needed for act 1. | 0:42-1:40 |
| Act 1: first answer | 20% | The obvious explanation. Let it seem complete. | 1:40-3:40 |
| Turn | 3% | "Except that does not explain..." Break the obvious answer. | 3:40-4:00 |
| Act 2: complication | 25% | The real mechanism, one layer at a time. Re-hook every 60-90 s. | 4:00-6:30 |
| Midpoint reward | 5% | Pay off the oldest open loop. Give a visual "aha". | 6:30-7:00 |
| Act 3: consequence | 20% | What it means, who is affected, what is unknown. | 7:00-9:00 |
| Payoff | 6% | Answer the hook question in one plain sentence. | 9:00-9:36 |
| Close + CTA | 4% | One next step, tied to the topic. Then stop. | 9:36-10:00 |

### Open loops

- Plant at most 3 open at once. Close each within 4 minutes or the viewer forgets it.
- A loop is a specific unanswered question, not a vague promise. Good: "Why did the second bridge, built to the same drawings, survive?" Bad: "Stay tuned for something surprising."
- Close loops in the order the viewer will feel them: oldest first, biggest last.
- Re-hook at every act boundary with a fresh question that the next act answers.

### Signposting

Tell the viewer where they are, in plain words, at most once per act: "So that is the first reason. The second one is stranger." Number lists only up to 3. Avoid "In this video we will cover...".

### Sentence craft

- One idea per sentence. Subject early, verb early.
- Prefer concrete verbs ("the price doubled") over nominalisations ("there was a doubling of the price").
- Numbers: round for the ear ("about forty percent"), exact on screen. Never read more than one number per sentence.
- Write for the ear: spell out symbols, avoid parentheses, avoid "the former/the latter".
- Contractions on (it's, don't) unless the persona is formal.
- Questions: at most one rhetorical question per 60 s.

### Shorts (30-60 s)

| Segment | Seconds | Words at 180 WPM |
|---|---|---|
| Hook (visual + line) | 0-3 | 6-9 |
| Setup | 3-12 | 25-28 |
| Turn | 12-35 | 60-70 |
| Payoff | 35-50 | 40-45 |
| Loop line (optional, leads back into the hook) | 50-55 | 10-15 |

No CTA in the first 50 s. The last line can rhyme with the first line so the replay feels seamless. One idea per Short.

### CTA rules

- One CTA per video, placed after the payoff, not before.
- Tie it to the content: "If you want the version of this for X, that video is here." No "smash that like button".
- Mid-roll subscribe asks only after the midpoint reward, max 8 words.

### Persona and voice

- Write a 4-line persona card at the top of the script: who, attitude, vocabulary limits, one verbal habit (e.g. "admits uncertainty plainly").
- For own-voice creators, copy their sentence length habits from past scripts. Do not invent catchphrases.

Long material: `references/hook-formulas.md`, `references/banned-phrases.md`, `references/rhythm-and-formats.md`.

## Quality checklist

- [ ] Every paragraph starts with a beat id `[Bxx]`; ids are sequential and match `story/outline.md`.
- [ ] Runtime estimate within +/- 8% of target at the genre WPM (`script_lint.py`).
- [ ] Hook names something concrete within the first 12 words; no greeting, no channel name.
- [ ] At most 3 loops open at any time; every loop closed.
- [ ] Zero banned phrases; no sentence over 30 words; sentence-length standard deviation >= 5 words.
- [ ] Every factual sentence carries a ledger comment; no unverified claim stated as fact.
- [ ] Payoff answers the exact hook question.
- [ ] One CTA, after the payoff.
- [ ] User approved hook (Gate 1) and script (Gate 2); both recorded in `brief.md`.

## Common mistakes

- Opening with context ("Since the dawn of time..."). Start inside the story.
- Teasing without paying off. Every tease is a debt.
- Writing for the page: long clauses, parentheses, "as shown above".
- Stacking numbers. Two numbers in one sentence lose both.
- Ending on a summary of everything. End on the answer, then the CTA.
- Copying a reference channel's catchphrases or sign-off.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Script 20% over runtime | Cut the context beat first, then merge act 2 sub-points. Never speed the voice to fit. |
| Sounds robotic when read aloud | Run the rhythm pass again; add contractions; break one long sentence into a short punch + a long follow. |
| Lint flags low sentence variance | Rewrite every third sentence as a 2-5 word sentence. |
| Hook feels like clickbait | Make sure the payoff exists in the script and matches the hook literally. |
| Retention data shows a drop at 0:30-0:45 | The stakes beat is abstract. Replace it with one person or one object affected. |
| User says "make it sound like me" | Ask for 2 past scripts or a transcript; measure their average sentence length and contraction rate; match those numbers. |

## Works with

- Receives from: `story-architecture` (outline, beats), `deep-topic-research` and `source-verification` (ledger), `channel-niche-strategy` (persona, audience).
- Hands to: `voiceover-direction` (performance pass, TTS or recording), `storyboard-shot-planning` (beats become shots), `youtube-publishing-kit` (title promise must match the hook), `kinetic-typography-style` (Shorts text hooks).
- Orchestrated by: `video-explainer`; niche rules from `*-playbook` skills (for example `math-channel-playbook`, `global-news-playbook`).
