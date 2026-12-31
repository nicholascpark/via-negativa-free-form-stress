# Via Negativa Exploration

A deus ex machina for creative work.

However capable a model becomes, it can only follow from what it already holds. This short skill empties out the obvious answer, lets in one image from chance, and makes it earn its place.

**Empty → receive → unsay → earn.** The whole method is in [SKILL.md](SKILL.md), including how to call it across thousands of agents.

## Use it

Point an agent at `SKILL.md` and give it the real problem:

> Use via-negativa-exploration on this. Everyone's version of this screen looks the same, and I want to know what it is without that.

The starting image comes from the system's own randomness:

```sh
python3 scripts/draw.py
```

> the sound of salt on a rope, smelled as a shape; remove what announces it

`python3 scripts/draw.py 500` gives 500 different images, one for each branch of a large search.

The words live in [scripts/pool.json](scripts/pool.json). Replace them with things that have stopped you.

## Does it work?

For variety, yes, so far. Across three creative briefs, ten runs with this skill gave 6.9 distinct usable ideas on average, against 3.7 from a strong plain prompt, and it led on every brief. The bar was set before the run. [The benchmark](bench/README.md) has every result.

Against other published ideation methods, it is level: it tied with all three on variety, in 236 words where the two rival skills use 1,800 and 4,300.

For beauty, not so far. In one long design job ranked blind by a person, a plain prompt took first place and the skill took second.

Not shown: that the ideas are more beautiful, that the dice alone are the cause, or that it holds with other models. On problems with a right answer, the skill has no advantage.

## Earlier versions

`references/`, `examples/`, `experiments/` and the other scripts belong to the longer protocol this replaced. The current skill does not load them. That protocol's `SKILL.md` and README are at commit `0336ca8`.

## License

Code: MIT. The two sample photographs keep their own CC BY 2.0 licence, credited in [their attribution file](examples/semantic-exploration/images/README.txt).
