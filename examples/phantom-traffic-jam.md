# Worked example: phantom traffic jams (Short + long-form hook options)

## User request

> "Write a 45-second Short for my explainer channel: why traffic jams appear on a motorway when there's no accident. Calm, slightly nerdy, first person. My outline is in story/outline.md."

## What the skill does

1. Reads `brief.md` (format: short, genre: explainer, voice: ElevenLabs narrator), `story/outline.md` (5 beats) and `research/ledger.md`.
2. Budget: 45 s x 3 words/s = about 135 words at 180 WPM.
3. Writes three hooks for Gate 1:

| Option | Formula | Hook (Shorts, <= 22 words) |
|---|---|---|
| A | Wrong answer | "There was no crash. No roadworks. No police. And you still sat there for twenty minutes." |
| B | Challenge | "One driver taps the brakes. Watch what happens to the car fifty places behind." |
| C | Single detail | "See this tiny red gap between two cars? It is moving backwards. That is your traffic jam." |

User picks **B** (most visual; the storyboard can show the wave). Recorded in `brief.md`:

```
## Decisions
- 2026-12-14 hook: option B (challenge) approved by user
```

4. Draft (ledger rows are hypothetical labels for this example; the real claims come from the project ledger):

```
[B01] Hook
One driver taps the brakes. Watch what happens to the car fifty places behind.

[B02] Setup
Nothing, at first. Then the car behind brakes a little harder, because reaction time is never zero. <!-- L03 -->
The next one brakes harder again.

[B03] Turn
Each driver overreacts by a tiny amount. Add those tiny amounts together and a gentle tap becomes a full stop.
The stop doesn't stay where it started. It travels backwards, against the traffic. <!-- L04 -->
So the people stuck in it never see a cause. The cause left long ago.

[B04] Payoff
That's a phantom jam. No crash. Just a wave made of people, moving the wrong way.
The fix is boring. Leave a bigger gap, brake early, brake gently. You absorb the wave instead of passing it on.

[B05] Loop line
Next time you stop for no reason, look back. Someone just tapped the brakes.
```

5. Lint:

```
$ python3 scripts/script_lint.py script/script.md --format short --target-sec 45
PASS  136 words, 5 beats, ~0.8 min at 180 WPM (target 0.8 min)
sentence length mean 7.2 sd 3.1, short share 47%
```

(Exact numbers depend on the final wording; any WARN is fixed or justified in the script's "Lint result" section.)

6. Gate 2: shows the script, asks "Approve this script for voice direction?" Approval is recorded, then `voiceover-direction` receives: persona (calm, nerdy, first person), genre preset "Shorts", lines that must land: B03 last sentence, B04 first sentence.

## Long-form version of the same topic (excerpt of the beat plan)

| Beat | Role | Words | Loop |
|---|---|---|---|
| B01 | Hook (challenge) | 40 | plants L-A "where does the jam come from?" |
| B02 | Stakes | 60 | "you lose X hours a year" only if the ledger has a verified figure; else cut |
| B05 | Act 1 | 120 | obvious answer: "too many cars" |
| B08 | Turn | 45 | "but the same road flows fine at the same density on other days" (ledger-backed or dropped) |
| B13 | Midpoint reward | 80 | closes L-A with the backward-moving wave visual |
| B17 | Payoff | 90 | answers the hook question literally |
