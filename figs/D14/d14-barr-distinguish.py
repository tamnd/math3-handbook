"""D14, Chapter 9, fig:barr-distinguish. Truth tables under the test "more than two gates".

The program finds all functions of three variables with at most two gates and applies the test to both lists.
"""

from random import Random

from mhb.figlib import figure, tint

BASE = [0, 255] + [sum(1 << i for i in range(8) if i >> v & 1) for v in (2, 1, 0)]


def step(known):
    out = set()
    for i, g in enumerate(known):
        for h in known[:i]:
            for t in range(16):
                out.add(sum((t >> (2 * (g >> i & 1) + (h >> i & 1)) & 1) << i for i in range(8)))
    return out | set(known)


ONE = step(BASE)
EASY = set().union(*(step(BASE + [f]) for f in ONE))
assert (len(ONE), len(EASY)) == (38, 152)


def keyed(y):
    z = [i ^ y for i in range(8)]
    return sum(((v >> 2 & v >> 1 ^ v) & 1) << i for i, v in enumerate(z))


FAMILY = [keyed(y) for y in range(8)]
r = Random(3)
RANDOM = [r.randrange(256) for _ in range(8)]
HITS = [f not in EASY for f in RANDOM]
assert len(set(FAMILY)) == 8 and all(f in EASY for f in FAMILY)
assert sum(HITS) == 3

ALT = ("Two grids with eight rows and eight columns; filled cells are values 1. Left, with the title random: eight random truth tables, and "
       f"{sum(HITS)} rows have a mark at the right, where the test accepts. Right, with the title family: the eight truth tables of the family, and no row has a mark.")


@figure("d14-barr-distinguish", size=(4.7, 2.1), alt=ALT)
def draw(c):
    for x0, title, rows in ((0, "random", RANDOM), (11, "family", FAMILY)):
        c.text((x0 + 4, 8.6), title, size="small")
        for k, f in enumerate(rows):
            for i in range(8):
                c.polygon([(x0 + i, 7 - k), (x0 + i + 1, 7 - k), (x0 + i + 1, 8 - k), (x0 + i, 8 - k)], color="muted",
                          fill=tint("accent", 0.45) if f >> i & 1 else "white")
            if f not in EASY:
                c.point((x0 + 8.7, 7.5 - k), color="ink", r=2.6)
    c.view(-0.3, 20, -0.2, 9.2)
