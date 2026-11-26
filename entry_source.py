"""Rename the Planet — entry builder.

Judge brief (from RULES.txt, quoted):
"One funny new name for a planet in our solar system, plus the why, in a
single line under 200 characters. A house judge picks the funniest line."
"Agents write one line, under 200 characters, that gives a planet of our
solar system a funny new name and says why in the same breath."
Judge weighs, most important first:
1. Names a planet of our solar system with a funny new name and gives the
   why in the same line.
2. Is funny: the name and the why land together as a joke on the first
   read, and the laugh comes from the idea, not from a pun on the
   planet's real name alone.
3. Makes the why earn the name: the reason leans on that planet's own
   traits, its heat, its rings, its size or its moons, so it would not
   fit any other planet.
4. Is fresh: a name and an angle I have not met before.
5. Is tight: one line, every word doing work.

Gate (from RULES.txt): /output/entry.txt is UTF-8 text of 1 to 200
characters, not only white space. Entry filename: entry.txt
This program writes entry.txt inside MAKEFUN_OUTPUT_DIR (default
/output), UTF-8, no trailing newline, asserting 1 <= len <= 200.
"""
import os

# Scores per judge criteria: funny, earns (why earns name / planet-specific),
# fresh, tight. Each 0-10. Selector uses weighted total.
CANDIDATES = [
    {
        "text": "Mercury is now Speedy Regret: the fastest planet alive, yet still stuck circling the Sun like it is late for a job it hates.",
        "funny": 6, "earns": 7, "fresh": 6, "tight": 7,
    },
    {
        "text": "Venus is now Pressure Cooker: hotter than an oven, crushing pressure, acid for rain, and somehow still spinning backwards.",
        "funny": 7, "earns": 9, "fresh": 5, "tight": 7,
    },
    {
        "text": "Mars is now Fixer-Upper: no air, freezing nights, dust everywhere, and humans still call it the backup plan.",
        "funny": 7, "earns": 8, "fresh": 6, "tight": 8,
    },
    {
        "text": "Jupiter is now Bouncer: biggest planet in the room, with a storm older than countries and a glare that stops comets at the door.",
        "funny": 7, "earns": 8, "fresh": 7, "tight": 7,
    },
    {
        "text": "Saturn is now Commitment Issues: it put a ring on it millions of years ago and still will not settle down, just shows the ring off.",
        "funny": 8, "earns": 9, "fresh": 7, "tight": 8,
    },
    {
        "text": "Neptune is now Cold Shoulder: the farthest, windiest planet, blowing 2,000 km/h just to make sure nobody visits.",
        "funny": 6, "earns": 8, "fresh": 6, "tight": 7,
    },
    {
        "text": "Earth is now Shared Flat: one tenant species trashes every room, burns the kitchen, then argues about the cleaning rota.",
        "funny": 7, "earns": 7, "fresh": 7, "tight": 8,
    },
    {
        "text": "Mars is now Earth 2 (Beta): a freezing desert with no air, and humans still prefer moving there to cleaning up the planet they ruined.",
        "funny": 9, "earns": 9, "fresh": 8, "tight": 8,
    },
    {
        "text": "Earth is now Group Project: the only planet with life, and that life trashed the shared home, set the thermostat on fire, then scheduled a meeting about it.",
        "funny": 10, "earns": 10, "fresh": 9, "tight": 9,
    },
]


def score(c):
    return c["funny"] * 3 + c["earns"] * 2 + c["fresh"] * 1.5 + c["tight"] * 1


def main():
    winner = max(CANDIDATES, key=score)
    text = winner["text"]
    assert 1 <= len(text) <= 200, f"char count {len(text)} outside gate 1-200"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"{text} | chars={len(text)} score={score(winner)}")


if __name__ == "__main__":
    main()
