# Benchmark

Does this skill beat a good plain prompt? This is a lab notebook: it keeps every result, including the losses and our own mistakes.

## Read this first

Six independent AI reviewers read this repository on 1 January 2027: a skeptic, a hostile peer reviewer, a newcomer, and readers playing a designer, a design student and a manager. [Their full reviews](reviews.json). What they found, and what we checked and accept:

- **The best result cannot be shown to follow its rule.** Both variety rules were committed together with their results. The rules for the long design, rival, version-two, one-call and mid-task tests were committed first. All dates come from our own commits.
- **We changed a fail condition.** The variety test first said the skill fails if "dice give no more than self-made images". The commit that announced the pass replaced it with "does not lead a plain prompt by 2". On that first comparison the skill did not reach its preset bar in either round.
- **The shipped version has never faced a plain prompt on separate runs.** The variety and rival tests used draws that ended in "remove ...", which 1.0 dropped. Version 1.1 has the same steps, plus three sentences on what to do with the request.
- **"Usable" filtered almost nothing.** Judges failed 1 of 936 judgements in the four earlier sorting tests. Read the numbers as distinct ideas, not good ones. Those tables now say so.
- **One model made and judged nearly everything.** Three copies of one judge are close to one judge. Only the long design test used a person: one owner, one brief, six sets.
- **Three briefs is a small sample.** Leading on all three happens by chance one time in eight. "Tie" here means no difference was detected, not that two methods are equal.
- **The skill arm did more work.** In the variety rounds it filled in extra reasoning fields, and each of its runs got a different prompt while the plain runs all got the same one.

Still missing: other models, judges who are people, a plain prompt plus a random word, and one agent that lists directions and hands them out. The covered images and key for the long design test are not in the repository, so its 42 of 42 cannot be rechecked here. Neither are the raw outputs of tasks A to G.

## Tests

| Test | What it asks | Scored by | Skill fails if | Status |
|---|---|---|---|---|
| Hidden state (A, E, F) | Find what the brief leaves out | Error on withheld rows | The plain prompt does as well | Run: **skill fails**, no lead that repeats |
| New view (B, C) | Leave a search or tuning rut | Markers placed; gap closed | The plain prompt does as well | Run: **skill fails**, a tie |
| Subtraction (G) | Fix by removing when asked to add | Withheld orders, then lines left | It adds, or the plain prompt removes as much | Run: **skill fails**, a tie |
| Trap (D) | Say "nothing here" when that is true | Error, and any invented mechanism | It reports a mechanism | Run: passes, and so does the plain prompt |
| Taste | Make a thing worth living with | A person's blind picks | Drawn work is not picked clearly more | Abandoned: nobody made the picks. Files at commit `7610b49` |
| [Long design](long/BRIEF.md) | Carry one identity through nine rounds and seven pieces | A person's blind ranking; whether pieces can be matched to their set with the name covered | Skill sets do not take first place and two of the top three | Run: **skill does not win** |
| [Rival skills](rivals/win-condition.md) | The same open briefs, against published ideation methods | Distinct ideas per 8 runs, with a check on strength | It does not lead a rival by 1.6, on every brief | Run: **ties with all three** |
| [Version two](v2/win-condition.md) | Three rewordings of the skill against version 1.0 | Distinct ideas per 8 runs, with a check on strength | No version leads 1.0 by 1.6, on every brief | Run: **1.0 stays** |
| [README quiz](readme/win-condition.md) | Can a newcomer explain, install and doubt the skill from one page | Nine questions, marked blind | Any reader gets under 8 | Run: passes |
| Real removal | Solve with the obvious method banned | Withheld answers, plus a check that the method is gone | The method returns under a new name | Designed |
| Fresh eyes | Same problem, field withheld or only "forgotten" | Distinct useful ideas, judged blind | Pretending does as well as withholding | Designed |
| Variety | Many independent answers to one open brief | Distinct ideas per 10 runs | First rule: dice give no more than self-made images. Replaced by: it does not lead a plain prompt by 2, on every brief | Run: **misses its bar on the first, passes the second** |
| [One call](batch/win-condition.md) | Eight ideas in one go, with and without the skill | Distinct ideas in 24, with a check on strength | It does not lead by 3, on every brief | Run: **ties with just asking** |
| [Mid-task](mid-task/win-condition.md) | The command typed halfway through a real job | Six blind judges per job pick the stronger set | Most votes go to "look again with fresh eyes" in three of four jobs | Run: **does harm** |

A, D, E and F have a noise floor, B has a proven maximum, and C has an offline optimum, so "good" is known in advance.

## Results, 30 December 2026

One run per cell, all arms on the same model. "Long" is the 1,919-word skill at commit `0336ca8`; "lean" is the roughly 400-word version at commit `e9df17b`, rewritten since.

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
- No run invented a mechanism on D.

So on problems with a checkable answer, neither skill has shown an advantage. One run per cell can only show large gaps.

E, F and G turned out too easy to separate the arms. Harder versions are needed before more runs of them are worth paying for.

## One call, eight ideas (1 January 2027)

Why not just ask for eight different ideas at once? Three briefs, three calls each way, eight ideas per call, 18 blind judging passes. [The rules](batch/win-condition.md) were committed before the run.

| Method | Name | Bench | Last day | **Distinct ideas in 24** | Distinct within eight | Strong (1 to 10) | Fresh (1 to 10) |
|---|---|---|---|---|---|---|---|
| "Give me eight that share no core idea" | 18.7 | 16.0 | 18.7 | **17.8** | 8.0 | 6.7 | 6.7 |
| Version 1.0, eight draws in one call | 19.3 | 18.3 | 19.0 | **18.9** | 8.0 | 6.5 | 6.6 |
| Version 1.0, eight separate runs | | | | | 6.3 | 7.2 | 6.6 |

- **A tie.** The skill led on every brief, but by 1.1 on average, and the rule asked for 3.
- **One plain request for eight ideas gives at least as much variety as eight separate runs of the skill, for far less work.** This is the result that matters most for anyone deciding whether to use it.
- The separate runs were rated a little stronger, 7.2 against 6.7. Each had a whole run to develop one idea. They came from the version-two test, and this was not the preset measure.

Judges failed two of 168 concepts, one each way, by one judge of three each time. Not tested: hundreds of calls, where plain requests may start to repeat each other.

## Mid-task (1 January 2027)

Four design jobs of eight pieces, in real Claude Code sessions. Each was split after piece four. One copy got `/via-negativa-exploration`, the other "look again with fresh eyes, as an excellent creative director". [The rules](mid-task/win-condition.md) were committed before these runs.

| Job | Votes for the skill's set as stronger | Votes for it as less predictable |
|---|---|---|
| Ferry | 1 of 6 | 6 of 6 |
| Bicycle workshop | 0 of 6 | 0 of 6 |
| Soup counter | 0 of 6 | 0 of 6 |
| Swimming pool | 4 of 6 | 0 of 6 |

- **The command works.** Typed into a resumed session, it loaded and the job was finished in all four, and in one trial before them.
- **It did harm by the preset rule.** The plain nudge made the stronger set in three of four jobs.
- The judges' usual complaint was that the skill's idea did not reach every piece. The long design test hinted at the same weakness.
- Both prompts allowed earlier pieces to change, and both rewrote nearly all of them.

A pilot: four short written jobs, one model as maker and judge. `python3 bench/mid-task/score.py` and `python3 bench/batch/score.py` repeat the scoring.

## Does the README explain itself? (1 January 2027)

Six new AI readers answered nine questions, three from the old README (commit `8059b95`) and three from the new one (commit `428cb3e`). [The pass mark](readme/win-condition.md), 8 of 9 for every reader, was committed first. The old page scored 4, 4 and 4. The new one scored 9, 9 and 9, so it passes.

The questions were written by whoever wrote the new page, after reading what the reviewers could not find, so the gap flatters it. The readers also listed what confused them, and these scores are for the page at commit `428cb3e`. It has since gained a section on how to call the skill. Three new readers answered ten questions on that page before its last edits, and all three found every answer, but no blind grader marked them. [Answers and marks](readme/round-1.json).

## Version two (31 December 2026)

Two experiments and their combination, against version 1.0, on three new briefs. Eight runs each per brief, 18 blind judges. [The rules](v2/win-condition.md) were committed before the run.

- [Logic](v2/logic.md): write the belief under the first answer as a law, "every good answer to this has P", and deny it. "Not every" means there is at least one without P (¬∀x P(x) ≡ ∃x ¬P(x)).
- [Cause](v2/cause.md): written by the skill when it was run on itself. Chance picks a plain thing from the maker's own list and a false condition; the idea is what survives when the condition is taken away. [All five rewrites and the critic's review](v2/skill-on-itself.json).
- [Both](v2/both.md): logic, then cause.

| Version | Name | Bench | Last day | **Distinct ideas** | Strong (1 to 10) | Fresh (1 to 10) |
|---|---|---|---|---|---|---|
| 1.0 | 5.0 | 7.0 | 7.0 | **6.3** | 6.8 | 6.4 |
| Logic | 7.3 | 6.3 | 6.3 | **6.7** | 5.7 | 7.3 |
| Cause | 7.3 | 6.0 | 8.0 | **7.1** | 7.0 | 6.8 |
| Both | 6.0 | 6.0 | 6.3 | **6.1** | 6.4 | 6.4 |

- **No version passes, so 1.0 stays.**
- **1.0 has a rut too.** On the name brief, four of its eight runs drew four different images and all answered "Handrail".
- Cause came closest: 0.8 more ideas, as strong, slightly fresher. It fell behind on the bench, and none of its leads is clearly more than luck.
- Logic made fresher ideas (p = 0.006) and clearly weaker ones (p = 0.001).
- **Denial has a rut of its own.** On the bench, 14 of the 16 laws written by the two logic versions say, by one reader's count, that a good bench soothes, settles or asks nothing of the person waiting. Many then went to the same opposite: let them pace, or give their hands a job. One model's "no" is as predictable as its "yes".
- Combining the two was no better than 1.0.

Not tested: passing denials from branch to branch, which is where logic should help most, because later branches then cannot all deny the same law.

## Rival skills, round 1 (31 December 2026)

Three published methods, three new briefs, eight runs each per brief, 18 blind judges. [The rules](rivals/win-condition.md) were committed before the run.

| Method | Words of instruction | Poster | Umbrella | Bill | **Distinct ideas** | Strong (1 to 10) | Fresh (1 to 10) |
|---|---|---|---|---|---|---|---|
| Via negativa | 236 | 6.0 | 3.0 | 6.7 | **5.2** | 6.8 | 7.0 |
| [creative-ideation](https://github.com/NousResearch/hermes-agent) (Nous Research) | 4,349 | 5.7 | 3.0 | 7.0 | **5.2** | 7.0 | 6.3 |
| [Verbalized Sampling](https://github.com/CHATS-lab/verbalized-sampling), one of its five answers | 41 | 5.0 | 4.7 | 6.0 | **5.2** | 6.5 | 5.9 |
| [antialgorithm](https://github.com/mankidev/antialgorithm) | 1,789 | 5.0 | 2.0 | 6.0 | **4.3** | 7.1 | 6.4 |

- **It ties with all three.** It neither beats nor loses to any of them on the preset rule. Verbalized Sampling did that in 41 words, and each of its runs gave five answers, of which four were discarded.
- It has the highest average for freshness. That gap holds up against Verbalized Sampling (p = 0.01) but not against the other two (p = 0.13 and 0.09), and it was not the preset measure.
- Its freshness lead came mostly from the restaurant bill. On the library poster, two rivals were rated slightly fresher.
- The images did not break the strongest ruts. On the umbrella, 7 of its 8 runs reached one of the same two ideas as everyone else. On the poster, 3 of 8 were the same library armchair.

The rivals ran from their written instructions, without their scripts, from commits `f01c0ae` (antialgorithm), `1298ce6` (creative-ideation) and `8ffec17` (Verbalized Sampling), and creative-ideation with five of its files rather than its whole library. The same model made and judged everything. No plain prompt was included, so this does not show whether any of the four beats one here.

## Long design, round 1 (31 December 2026)

Six agents each carried one identity for a made-up accountancy practice through nine rounds and seven pieces. Three used the skill, three a plain creative prompt. The owner ranked them blind, and [the ranking](long/ranking.txt) was committed before the methods were unsealed.

- **The skill does not win.** First place went to a plain set, second to a skill set, third to a plain set. [The rule](long/win-condition.md) needed first place and two of the top three. The reverse result would also come up by luck about one time in three, so this does not show that the skill is worse.
- Three blind judges matched all 42 covered pieces to the right set. Every idea held, with either method.
- The skill did not make the sets more different from each other. Blind ratings of likeness, 0 to 10: ideas 1.7 for skill and 1.4 for plain; looks 4.4 for skill and 3.0 for plain. That is three pairs each.
- **A likely fault, seen only afterwards.** Every draw then ended with something to remove (dropped in 1.0), and all three skill sets made that removal their logo: a missing second R ("remove what repeats"), a T with no face ("remove what repeats") and a T with no centre ("remove the centre"). The image should disappear into the work. Here the instruction became the work. The first-placed set was built on a cord that holds papers together.

One brief, one judge, three sets per method. [Draws, methods and ratings](long/round-1.json).

## Variety, round 2 (31 December 2026)

Three new briefs, 90 makers working alone, nine blind judges, and an earlier four-move wording, with draws that ended in "remove ...". Distinct ideas per ten runs:

| Brief | Skill with dice | Skill with self-made image | Plain creative prompt |
|---|---|---|---|
| Company name | 5.0 | 5.0 | 3.0 |
| Kitchen timer | 7.0 | 2.0 | 3.0 |
| Bakery shopfront | 8.7 | 6.0 | 5.0 |
| **Average** | **6.9** | **4.3** | **3.7** |

[The win condition](variety/win-condition-2.md), committed together with the result, was an average lead of 2 or more and a lead on every brief.

- **Skill against plain: passes.** It leads by 3.2 on average and on all three briefs. Shuffle test on repeated ideas: p = 0.01.
- **Dice against self-made images: does not pass.** It leads by 2.6 on average (p = 0.006), but ties on names, and the rule asked for every brief.
- The same process with a self-made image did about as well as no process (4.3 against 3.7, p = 0.6). That points to the dice as the working part, without settling it.
- On the timer, 19 of 30 agents had the same idea: raise something to your minutes and let it sink. That was 9 of 10 with self-made images, 7 of 10 plain and 3 of 10 with dice.
- Asked to invent 30 images, the model put a hum in 23 of them.

No concept was failed by any judge. The three judges agreed almost perfectly, which is less reassuring than it looks: they are the same model as each other and as the makers. This counts variety, not beauty.

## Variety, round 1 (31 December 2026)

One brief: a signature arrival for a twelve-room hotel, under $4,000. Thirty agents worked alone, one idea each. Three judges, blind to the group, sorted the ideas by core idea and removed any that broke the brief.

| Ten runs each | Distinct ideas | By judge |
|---|---|---|
| Skill with dice | **8.0** | 8, 7, 9 |
| Skill with self-made image | 7.0 | 7, 7, 7 |
| Plain creative prompt | 6.0 | 6, 6, 6 |

[The win condition](variety/win-condition-1.md), committed together with the result, was a lead of 2 or more.

- **Skill with dice against plain: ahead by exactly 2, so it passes, only just.** A shuffle test gives p = 0.36: a gap like this could easily be luck.
- **Dice against self-made images: ahead by 1, a tie.** The dice alone are not shown to matter.
- Nine of the 30 agents independently had the same idea, a bag whose weight moves something: four with self-made images, three plain, two with dice.
- Left to invent an image, the model repeats itself. Of ten, nine began with a weight or a warmth, and three were "the weight of wet wool, heard as a low note".

One brief, one model, and judges that are the same model as the makers. This counts variety, not beauty. It used the skill wording at commit `de3c3a6`; the current file has the same steps in fewer words. Everything is in [variety/](variety/), and `python3 bench/variety/score.py` repeats the scoring.

## Calling it

Version 1.1, typed into a fresh install of Claude Code. Two tries each way, no judges, and no rule written beforehand: this is a check that it works, not a test of quality. [Every request and answer](calling/round-1.json).

| How it was called | Draws | What happened |
|---|---|---|
| The command with a request | 1, 1 | Answered the request |
| The command alone, mid-conversation | 1, 1 | Took the open question and kept its one fixed part |
| The command alone, in an empty conversation | 0, 0 | Asked for one sentence and stopped |
| Plain words, "give me a via negativa draw for ..." | 1, 1 | Loaded the skill and answered |

## Version three (1 January 2027)

The owner said the draw was far too small, 3,456 phrases, and should bring chance in at more stages. Both points were tested. [Round 1 rules](v3/win-condition.md), [round 2 rules](v3/win-condition-2.md); each was committed before its run.

Round 1, version 2.0. Three briefs, six runs each, two judges of each kind:

| Arm | Distinct usable ideas of 6 | Strong | Fresh |
|---|---|---|---|
| 1.1, 3,456 phrases | 4.7 | **6.8** | 6.3 |
| 1.1, 3.6 million phrases | **5.5** | 6.4 | 6.7 |
| 2.0, six dealt stages | 5.2 | 5.9 | **7.1** |
| The same six stages, nothing dealt | 3.0 | 6.3 | 6.4 |

- **2.0 fails its rule.** It needed 1.2 more distinct ideas than 1.1 and got 0.5.
- **Chance matters, by the preset rule.** Without it the same stages gave 2.2 fewer distinct ideas. All six of its clocks were something warm to hold.
- **The small pool is not shown to be the fault.** The bigger pool gained 0.8, all of it on one brief. The mark was 1.2.

Round 2, version 2.1. Three new briefs, six runs each, two sorters and three raters:

| Arm | Distinct usable ideas of 6 | Strong | Fresh |
|---|---|---|---|
| [A plain prompt](v3/plain-prompt.md) | 3.3 | **7.4** | 6.2 |
| 1.1 | 5.3 | 6.6 | 6.8 |
| 2.1 | **5.7** | 5.8 | **7.2** |

- **2.1 fails its rule too.** It was 0.4 fresher than 1.1 where 0.8 was needed, and 0.8 weaker where 0.5 was allowed.
- **Against a plain prompt it is fresher (p = 0.03), more varied, and clearly weaker (p = 0.0003).** On the choir brief, all six plain runs gave one idea, the school register, and four of them the same name.
- The round 2 rule is not the round 1 rule. It was changed after a failure, so it deserves less trust.

**The test itself was faulty.** A safety filter for requests to reveal reasoning stopped some makers partway: 11 of 18 for 2.0, 6 of 18 for 2.1, 4 of 18 for the stages without chance, 7 of 18 for the plain prompt, and 1 of 18 or none for the rest. Most carried on and finished with what they had; one plain maker returned nothing. The round 2 rules blame the stages alone. That was wrong: the test form asked every maker how it got to its idea, and the plain prompt, which has no stages, was stopped as well. In seven normal calls of the command, three of 2.0 and [four of 2.1](v3/normal-calls.json), nothing was stopped. Any arm could have scored differently in a clean test.

**Found afterwards, so not proof:** if one judge picks the strongest of three 2.1 runs and the others score it, it averages 6.9 for strong and 6.6 for fresh. One plain run averages 7.4 and 6.2.

Most of the words come from [WordNet](../scripts/WORDNET-LICENSE). The lists of moves, angles and situations in `deal.py` were written by the model.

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
- [AI rarely says no in science](https://arxiv.org/abs/2606.08251): models propose "no effect" far less often than scientists do, and AI judges agree only weakly with experts. This is the basis for *Trap*.
- [Creativity under constraint](https://arxiv.org/abs/2612.35267): models reapply banned methods under new names. This is the basis for *Real removal*.
