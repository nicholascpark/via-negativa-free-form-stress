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

Early signs, not proof. In [the benchmark](bench/README.md), ten runs with this skill gave 8 distinct usable ideas for one creative brief, against 6 from a strong plain prompt. That just met the bar set beforehand, and could still be luck. The dice alone were not shown to matter. On problems with a right answer, the skill has no advantage.

## Earlier versions

`references/`, `examples/`, `experiments/` and the other scripts belong to the longer protocol this replaced. The current skill does not load them. That protocol's `SKILL.md` and README are at commit `0336ca8`.

## License

Code: MIT. The two sample photographs keep their own CC BY 2.0 licence, credited in [their attribution file](examples/semantic-exploration/images/README.txt).
