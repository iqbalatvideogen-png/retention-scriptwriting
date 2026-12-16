# Banned phrases and patterns

These phrases mark a script as machine-written or filler. `scripts/script_lint.py` flags them (case-insensitive). Replace each with a concrete statement. The list is a starting point; add channel-specific tics to `banned_extra.txt` beside the script and pass `--extra` to the linter.

## Openers and closers

- "In today's video" / "In this video, we will"
- "Welcome back to the channel"
- "Have you ever wondered"
- "Since the dawn of time" / "Throughout history, humans have"
- "Buckle up" / "Grab a coffee"
- "Without further ado"
- "Let's dive in" / "Let's dive deep" / "deep dive"
- "In conclusion" / "To sum up" / "In summary"
- "And that's a wrap"
- "Don't forget to like and subscribe" / "smash that like button"

## AI-cliche vocabulary

- delve, delving
- tapestry, rich tapestry
- testament to
- navigate the complexities / navigating the landscape
- in the realm of
- ever-evolving, ever-changing landscape
- game-changer, game changing
- revolutionize, revolutionary (unless literal)
- unlock the secrets / unlock the power / unleash
- embark on a journey
- a symphony of
- multifaceted
- paradigm shift
- seamlessly
- pivotal role / plays a crucial role
- it's important to note / it is worth noting
- intricate dance / delicate balance
- stands as a / serves as a beacon
- shed light on
- at the end of the day
- the world of X

## Empty intensifiers and hedges

- truly, incredibly, absolutely (as filler)
- very unique, super important
- mind-blowing, insane, crazy (without a reason that follows)
- you won't believe
- literally (when not literal)
- basically, essentially (as a verbal tic, max once per video)

## Structural patterns (flagged by regex)

| Pattern | Why it fails | Fix |
|---|---|---|
| "It's not just X, it's Y" | Predictable AI construction | State Y directly. |
| "X isn't just A. It's B." | Same | Same |
| "But here's the thing" / "Here's the kicker" | Filler suspense | Say the thing. |
| "Whether you're A or B" | Generic audience padding | Name one audience. |
| "From A to B, ..." list opener | Catalogue tone | Pick the one example that matters. |
| Triple adjectives "fast, cheap, and reliable" every paragraph | Rhythm tic | Max one triad per 2 minutes. |
| Rhetorical question followed by "The answer? ..." | Formula | Answer in a normal sentence. |
| Sentence starting "So," three times in a minute | Tic | Cut "So". |

## Replacement examples

| Instead of | Write |
|---|---|
| "This plays a crucial role in the economy." | "One in five trucks on that road carries it." (if verified) |
| "Let's dive into the history." | "In 1931, a clerk filed a form nobody read." (if verified) |
| "It's a testament to human ingenuity." | Cut. Show the thing working. |
| "The results were truly mind-blowing." | "The results were ten times the prediction." (if verified) |
