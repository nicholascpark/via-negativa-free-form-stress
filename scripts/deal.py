#!/usr/bin/env python3
"""Deal one stage at a time: deal.py [stage], with what the last stage asked for on stdin, one item per line.

Chance comes from the system's entropy, so a deal cannot be replayed. The things, fields and people come from
WordNet, a dictionary made by people. Put your own things in scripts/mine.txt, one per line, and each deal uses one.
"""
import gzip, json, pathlib, secrets, sys

HERE = pathlib.Path(__file__).parent
CHANCE = secrets.SystemRandom()

# A move is one of these, done to one of those.
DO = """turn round|hand to someone else|make happen only once|make happen every day|slow down a hundred times|do before anyone asks
make impossible to undo|make easy to undo|hide until it is needed|put in plain sight|split between two strangers|let wear out on purpose
make the whole of it|take away and leave the gap|make cost something|give away|do twice, the second time differently|do badly on purpose where it does not matter
make the size of a room|make small enough to lose|leave unfinished for someone to finish|put somewhere it has never been|tie to the weather or the hour|let a mistake decide
make silent|make the loudest part|let a child run it|keep a record of|make depend on a second person|swap with the thing beside it""".replace("\n", "|").split("|")
TO = """who starts it|the first second|the last second|the wait|what it is made of|the part nobody looks at|who pays for it|where it stands
what is left behind afterwards|the proof that it worked|how it is asked for|the moment it goes wrong|what it is called|who is allowed in
the thing it replaces|how often it happens|the boring part|what people carry away|the rule everyone obeys|the person who looks after it""".replace("\n", "|").split("|")
STATE = """on their worst day|with one minute to spare|who has seen a thousand of these and is tired of them|who will have to repair it|who must live with it for thirty years
who wants to steal the idea|who distrusts anything clever|who will use it in the dark|who is paying with their own money|who will explain it to someone who was not there
who loved the old one|who notices only what is missing|who has to clean up after it|who will use it exactly once|who came by accident""".replace("\n", "|").split("|")

ABOUT = """who it is for|who does the work|when it happens|how long it lasts|where it is|what kind of thing it is|how many there are
what it asks of people|what it gives them|what it is trying to fix|what happens if nobody comes|what "good" means here""".replace("\n", "|").split("|")


def give(stage, text):
    print(f"STAGE {stage} of 6. {text.strip()}")


def hand_in(stage, what):
    return f"""
Hand in {what}, one per line, before you go on:
python3 {pathlib.Path(__file__)} {stage} <<'END'
...
END"""


def move():
    return f"{CHANCE.choice(TO)}: {CHANCE.choice(DO)}"


def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else "1"
    lines = [] if stage == "1" or sys.stdin.isatty() else [x.strip() for x in sys.stdin if x.strip()]
    need = {"1": 0, "2": 8, "3": 6, "4": 2, "5": 2, "6": 1}
    if stage not in need or len(lines) < need[stage]:
        sys.exit(f"Stage {stage} needs {need.get(stage, 'a number from 1 to 6, and')} lines on stdin. Got {len(lines)}.")
    world = json.loads(gzip.decompress((HERE / "world.json.gz").read_bytes()))

    if stage == "1":
        give(1, """THE RUT
Write the eight answers that come first, as different from each other as you can make them.""" + hand_in(2, "the eight answers"))
    elif stage == "2":
        things = [CHANCE.choice(world["kinds"][k]) for k in CHANCE.sample(list(world["kinds"]), 4)]
        mine = HERE / "mine.txt"
        if mine.exists() and (own := [x.strip() for x in mine.read_text().splitlines() if x.strip()]):
            things[0] = CHANCE.choice(own)
        give(2, f"""THE GROUND
All eight are out: any copy of you would give them. So is what they take for granted about this: {CHANCE.choice(ABOUT)}.
From here on, something else is true there.

Four real things, picked by chance:
""" + "\n".join(f"- {t}" for t in things) + """

Make six new ideas. Each runs on how one of these really works: what it does over time, what it needs, what it gives up.
Not on its looks, its mood or what it stands for. Use all four, and join two of them at least twice.
No idea may mention, show or resemble them. Replace any idea that breaks a hard limit of the request.""" + hand_in(3, "the six ideas"))
    elif stage == "3":
        kept = CHANCE.sample(lines, 2)
        give(3, f"""THE CUT
Chance keeps two. The rest are gone, including your favourite.

1. {kept[0]}
   Its move. {move()}
2. {kept[1]}
   Its move. {move()}

Do each move literally first, then follow it until the idea has changed in kind, not in detail. It must still meet every hard limit.""" + hand_in(4, "the two changed ideas"))
    elif stage == "4":
        give(4, f"""THE HABIT
Put these two beside the six they came from:
1. {lines[0]}
2. {lines[1]}

They are cousins. They share a size, a tone, a kind of trick, a kind of person. Whatever they share beyond the request is now banned.
Make both again without it, working the way this field works: its questions and its idea of evidence, not its words.
- {CHANCE.choice(world["fields"])}""" + hand_in(5, "the two remade ideas"))
    elif stage == "5":
        give(5, f"""THE TASTE
You would pick one of these. You do not get to:
1. {lines[0]}
2. {lines[1]}

This person picks:
- {CHANCE.choice(world["people"])}, {CHANCE.choice(STATE)}

Let them choose, and say what would make them miss it if it were gone. Make that change.
It may make the idea stranger, truer or harder. It may not make it safer or plainer.""" + hand_in(6, "the one idea as it now stands"))
    else:
        give(6, f"""THE WORK
You have: {lines[0]}

Take the ladder away. Make the real thing the request asked for, exact and finished, in its own plain terms. Then check it:
- Every hard limit, one by one.
- A stranger who sees only the result understands it at once and wants it. If it needs a story to make sense, make it simpler, not louder.
- Whoever asked could start on it on Monday, and whoever looks after it would say yes.
- It is not one of the first eight in new clothes. If it is, go back to stage 2 once with the same eight.
Say nothing in the work about stages, chance, things, moves, fields or judges.""")


main()
