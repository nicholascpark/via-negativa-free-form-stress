# Via Negativa Exploration

Take the default answer away and see what is left.

A short skill for creative and aesthetic work: screens, names, identities, spaces, objects, writing. Left alone, a model drifts to the tasteful, likely answer. This takes that answer away, starts from an image drawn by chance, and lets a person's eye decide.

**Take away → receive → unsay → make → be judged.** The whole method is in [SKILL.md](SKILL.md), at about 400 words.

## Use it

Point an agent at `SKILL.md` and give it the real problem:

> Use via-negativa-exploration on this. Everyone's version of this screen looks the same, and I want to know what it is without that.

The starting image comes from the system's own randomness:

```sh
python3 scripts/draw.py
```

> the sound of salt on a rope, smelled as a shape; remove what announces it

The words live in [scripts/pool.json](scripts/pool.json). Replace them with things that have stopped you.

## Does it work?

Not shown yet. [The benchmark](bench/README.md) compares it with a one-paragraph plain prompt on tasks with sealed answers. On problems with a checkable answer it ties. Whether the draw helps where many answers could be right is still being tested.

## Earlier versions

`references/`, `examples/`, `experiments/` and the other scripts belong to the longer protocol this replaced. The current skill does not load them. That protocol's `SKILL.md` and README are at commit `0336ca8`.

## License

Code: MIT. The two sample photographs keep their own CC BY 2.0 licence, credited in [their attribution file](examples/semantic-exploration/images/README.txt).
