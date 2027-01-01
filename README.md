# Via Negativa Exploration

A short skill for Claude Code and other AI agents. It pushes design, naming and writing work off the first obvious idea by using a random image: a strange phrase, not a picture.

*Via negativa* means finding something by ruling out what it is not.

## How it works

1. **Empty.** Write down the answer you would give now. Set it aside.
2. **Receive.** Take one random image, in words, from a small script. No second draw.
3. **Unsay.** Rule out what the image shows, its cliché, and the first idea it gives you. Write one sentence about what is left.
4. **Earn.** Build that into something real. Never mention the image. Work that only makes sense with the image explained gets dropped.

One real run, picked because it is easy to follow:

| | |
|---|---|
| **Request** | A name for a repair shop that only fixes umbrellas. Two words at most |
| **Given up** | Second Canopy, the obvious kind of answer |
| **Image** | *the echo of a bruise turning yellow, heard as a colour* |
| **Ruled out** | Injury, healing, mixed-up senses |
| **What was left** | You know a thing is mended by one small sign, not by it looking new |
| **Result** | **Stays Up**. It is the test a customer does at the counter: open it, let go, and see if it holds |

The agent's instructions are in [SKILL.md](SKILL.md), under 300 words not counting the header. You can also do it with a pencil: pick one entry from each list in [scripts/pool.json](scripts/pool.json) with your eyes shut.

## Install

Needs git and Python 3. For Claude Code, in a terminal:

```sh
git clone https://github.com/nicholascpark/via-negativa-free-form-stress ~/.claude/skills/via-negativa-exploration
```

Start a new Claude Code session so it finds the skill. For any other agent, tell it to read and follow `SKILL.md`, then give your request.

## Use it

Type the command, then your request in the same message. One sentence is enough:

> /via-negativa-exploration A name for a bakery that opens at 4am, for people coming off night shifts

A good request says three things: what you are making, who it is for, and what cannot change. Leave out how to do it.

| You want | Type |
|---|---|
| A name | `/via-negativa-exploration A name for a repair shop that only fixes umbrellas. Two words at most` |
| A design | `/via-negativa-exploration The first screen of a running app for people who hate running. It needs one Start button` |
| A piece of writing | `/via-negativa-exploration The opening line of a speech for my sister's wedding. Nothing about fate` |
| A way out, when a job is stuck | `/via-negativa-exploration Every version of this poster looks the same. Keep the date and the title` |

With nothing after it, the command works on the open question in your conversation. If there isn't one, it asks you for a sentence.

Partway through a job, try "look again with fresh eyes" first: in our test that gave stronger work in three of four jobs. If you do call the skill there, say which finished parts to leave alone, or it may rework them.

## The random image

The image comes from your computer's own randomness. The agent gets it for you. To see one yourself, run this in the skill's folder:

```sh
python3 scripts/draw.py
```

> the sound of salt on a rope, smelled as a shape

The words in `scripts/pool.json` are meant to be replaced with your own.

## Does it work?

It changes where ideas start. We have not shown that it makes better work. [Every result, and what is wrong with our tests](bench/README.md).

| Question | Result so far |
|---|---|
| Do separate runs repeat each other less than with a plain prompt? | Yes on three briefs: on average, ten runs gave 6.9 different ideas, against 3.7 with the plain prompt. Earlier version |
| Is it better than asking once for eight different ideas? | **No. A tie**, and asking once is far cheaper. Version 1.0 |
| Is it better than other published methods? | No difference found against three of them: two other skills (creative-ideation, antialgorithm) and a 41-word prompt (Verbalized Sampling). Earlier version |
| Does it help halfway through a longer job? | **No.** "Look again with fresh eyes" did better in three of four. Version 1.0 |
| Does a person prefer the work? | **Not so far.** In the one test, a plain prompt came first and the skill second. Earlier version |
| Does it help with problems that have a right answer? | None shown |

You get version 1.1: the same steps as 1.0, plus what to do with your request. We checked that it works when called, not how good the results are. Nearly everything here was made and judged by one AI model. `SKILL.md` also has advice for running hundreds of AI agents at once, each with its own image. That is untested.

**So use it when** you want one strange starting point, and you will judge the result yourself. **Skip it when** you want a spread of options, where asking for eight is enough, or when a long job already has an idea that is working.

## Earlier versions

A longer earlier version is at commit `0336ca8`. Images used to end with an instruction such as "remove the centre". Logos started obeying it, with letters or parts of letters missing, so version 1.0 dropped the instruction.

## License

MIT.
