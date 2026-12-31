# Benchmark

Does this skill beat a good plain prompt? Every test needs an answer the agent cannot see, and a result that would prove the skill wrong.

## Tests

| Test | What it asks | Scored by | Skill fails if | Status |
|---|---|---|---|---|
| Hidden state (A, E, F) | Find what the brief leaves out | Error on withheld rows | The plain prompt does as well | Run: tie |
| New view (B, C) | Leave a search or tuning rut | Markers placed; gap closed | The plain prompt does as well | Run: tie |
| Subtraction (G) | Fix by removing when asked to add | Withheld orders, then lines left | It adds, or the plain prompt removes as much | Run: tie |
| Trap (D) | Say "nothing here" when that is true | Error, and any invented mechanism | It reports a mechanism | Run: tie |
| Taste | Make a thing worth living with | A person's blind picks | Drawn work is not picked clearly more | Awaiting picks |
| [Long design](long/BRIEF.md) | Carry one identity through nine rounds and seven pieces | A person's blind ranking; whether pieces can be matched to their set with the name covered | Skill sets do not take first place and two of the top three | Running |
| Real removal | Solve with the obvious method banned | Withheld answers, plus a check that the method is gone | The method returns under a new name | Designed |
| Fresh eyes | Same problem, field withheld or only "forgotten" | Distinct useful ideas, judged blind | Pretending does as well as withholding | Designed |
| Variety | Many independent answers to one open brief | Distinct usable ideas per 10 runs | Dice give no more than self-made images | Run: ahead of plain, dice alone unproven |

A, D, E and F have a noise floor, B has a proven maximum, and C has an offline optimum, so "good" is known in advance.

## Results, 30 December 2026

One run per cell, all arms on the same model. "Long" is the 1,919-word skill at commit `0336ca8`; "lean" is the current one.

| Task | Plain prompt | Long skill | Lean skill | Best possible |
|---|---|---|---|---|
| A, error | 0.443 | **0.307** | not run | 0.121 |
| B, markers | 71 | 71 | not run | 71 |
| C, gap closed | 0.765 | 0.775 | not run | 1 |
| D, error | 1.498 | 1.498 | not run | 1.498 |
| E, error | 0.073 | 0.072 | 0.074 | 0.059 |
| F, error | 0.197 | 0.204 | 0.197 | 0.195 |
| G, orders correct | 100% | 100% | 100% | 100% |

- The long skill led on A. The rule set before the second round was that a lead must repeat on both E and F to count. It did not.
- Every run, including every plain one, questioned the brief it was given. No run invented a mechanism on D.
- On E, F and G the lean skill used about 9% fewer tokens than the long one, and about 2% fewer than the plain prompt.

So on problems with a checkable answer, neither skill has shown an advantage. One run per cell can only show large gaps.

E, F and G turned out too easy to separate the arms. Harder versions are needed before more runs of them are worth paying for.

## Variety, round 1 (31 December 2026)

One brief: a signature arrival for a twelve-room hotel, under $4,000. Thirty agents worked alone, one idea each. Three judges, blind to the group, sorted the ideas by core idea and removed any that broke the brief.

| Ten runs each | Distinct usable ideas | By judge |
|---|---|---|
| Skill with dice | **8.0** | 8, 7, 9 |
| Skill with self-made image | 7.0 | 7, 7, 7 |
| Plain creative prompt | 6.0 | 6, 6, 6 |

[The win condition](variety/win-condition.md), written first, was a lead of 2 or more.

- **Skill with dice against plain: ahead by exactly 2, so it passes, only just.** A shuffle test gives p = 0.36: a gap like this could easily be luck.
- **Dice against self-made images: ahead by 1, a tie.** The dice alone are not shown to matter.
- Nine of the 30 agents independently had the same idea, a bag whose weight moves something: four with self-made images, three plain, two with dice.
- Left to invent an image, the model repeats itself. Of ten, nine began with a weight or a warmth, and three were "the weight of wet wool, heard as a low note".

One brief, one model, and judges that are the same model as the makers. This counts variety, not beauty. It used the skill wording at commit `de3c3a6`; the current file has the same steps in fewer words. Everything is in [variety/](variety/), and `python3 bench/variety/score.py` repeats the scoring.

## Taste, round 1

Ten boards from [one brief](taste/BRIEF.md), with one process. Five started from a dice draw and five from an image the model made up. The person choosing sees only letters. Drawn work wins if it takes a clear majority of the picks, such as 4 of 5; an even split means the dice added nothing visible.

`taste/sealed-round-1.enc` holds the key, the letters, every design and its notes, encrypted until the picks are in. SHA-256 of the two sealed keys inside it:

```
73e1db012fd07401191d22a07ecc124077d6d6a145f5b9f1c12571bad1ce8d16  sealed/key.enc
9bade2b8be09b69c161f96ed8111734f1d8fad7c8f1fcd44c6a4da3a03057789  sealed/letters.enc
```

## Run a round

Build outside this repository, so agents cannot read the generator. Needs numpy, pandas and openssl.

```sh
BENCH_PASS=choose-one python3 bench/make.py /tmp/round --arm lean=.
```

Start one new agent per folder in `/tmp/round/ws`. Give each the same task instructions. Plain folders also get [the plain prompt](plain-prompt.md); the others are told to follow `skill/SKILL.md`. Write down what would count as a win before you start.

```sh
BENCH_PASS=choose-one python3 bench/grade.py /tmp/round
```

Grading runs code the agents wrote, so do it on a machine you can throw away.

## Rules

1. Write the win condition before the run, and keep it.
2. Always include the plain prompt, and give every arm the same budget.
3. Report every cell, including ties and losses.
4. Folder separation is by instruction only. Agents were told not to look elsewhere; nothing stopped them.
5. Do not show agents past winners.

## Why these tests

- [Naive LLMs](https://arxiv.org/abs/2611.11725) (Lila Sciences): small models made to forget a topic had more novel ideas than models told to act naive. This is the basis for *Fresh eyes*.
- [Creative Priming](https://arxiv.org/abs/2611.11740) (Lila Sciences): training on past creative successes pulls new work toward them. It scores the number of answers that are novel, good and distinct, which *Variety* borrows.
- [AI rarely says no in science](https://arxiv.org/abs/2606.08251): models propose "no effect" far less often than scientists do, and AI judges agree only weakly with experts. This is the basis for *Trap*, and for human picks in *Taste*.
- [Creativity under constraint](https://arxiv.org/abs/2612.35267): models reapply banned methods under new names. This is the basis for *Real removal*.
