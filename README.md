# Via Negativa Exploration

Take the default answer away and see what is left.

A short skill for work that is stuck, or that risks looking like everyone else's. It asks an agent to do three things agents rarely do unprompted: remove something for real, take direction from outside its own head, and say no.

**Take away → receive → unsay → make → say no.** The whole method is in [SKILL.md](SKILL.md), at about 400 words.

## Use it

Point an agent at `SKILL.md` and give it the real problem:

> Use via-negativa-exploration on this. Everyone's version of this screen looks the same, and I want to know what it is without that.

For open choices, the skill draws an image from the system's own randomness:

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
