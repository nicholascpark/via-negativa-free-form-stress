# Via Negativa Exploration

A short skill for Claude Code and other AI agents. It pushes design, naming and writing work off the first obvious idea by using a random image.

*Via negativa* means finding something by ruling out what it is not.

## How it works

1. **Empty.** Write down the answer you would give now. Set it aside.
2. **Receive.** Take one random image, in words, from a small script. No second draw.
3. **Unsay.** Rule out what the image shows, its cliché, and the first idea it gives you. Write one sentence about what is left.
4. **Earn.** Build that into something real. Never mention the image. If the work is not good without it, drop it.

One real run, picked because it is easy to follow:

| | |
|---|---|
| **Brief** | The last moment of the last day of primary school, for sixty children |
| **Image** | *the temperature of fur against the nap, seen as an edge* |
| **What was left** | Not animal, softness or touch, but a surface that changes completely when you cross it the wrong way |
| **Idea** | The head takes down the "Please walk" sign and tells everyone to run down the corridor |

The agent's instructions are in [SKILL.md](SKILL.md), under 250 words. You can also do it with a pencil: pick one entry from each list in [scripts/pool.json](scripts/pool.json) with your eyes shut.

## Install

Needs Python 3. For Claude Code:

```sh
git clone https://github.com/nicholascpark/via-negativa-free-form-stress ~/.claude/skills/via-negativa-exploration
```

Then type the command, with the problem after it:

> /via-negativa-exploration Everyone's version of this screen looks the same. What is it without that?

It works partway through a job too. Say which finished parts to leave alone, or it may rework them. For any other agent, point it at `SKILL.md`.

The image comes from your computer's own randomness. The agent draws it for you, but you can try it from this folder:

```sh
python3 scripts/draw.py
```

> the sound of salt on a rope, smelled as a shape

The words in `scripts/pool.json` are meant to be replaced with your own.

## Does it work?

It changes where ideas start. We have not shown that it makes better work. [Every result, and what is wrong with our tests](bench/README.md).

| Question | Result so far |
|---|---|
| Do separate runs repeat each other less than with a plain prompt? | Yes on three briefs, 6.9 distinct ideas in ten against 3.7. That was an earlier version |
| Is it better than asking once for eight different ideas? | **No. A tie**, and asking once is far cheaper |
| Is it better than other published methods? | No difference found against three, one of them only 41 words long |
| Does it help halfway through a longer job? | **No.** "Look again with fresh eyes" did better in three of four |
| Does a person prefer the work? | Not in the one test: a plain prompt came first, the skill second |
| Does it help with problems that have a right answer? | None shown |

Nearly all of this was made and judged by one AI model. Using it across very large searches, as `SKILL.md` suggests, is untested.

**So use it when** you want one strange starting point, and you will judge the result yourself. **Skip it when** you want a spread of options, where asking for eight is enough, or when a long job already has an idea that is working.

## Earlier versions

The longer protocol this replaced is at commit `0336ca8`. The draw used to end with something to remove. That word leaked into the work as a style, so version 1.0 dropped it.

## License

MIT.
