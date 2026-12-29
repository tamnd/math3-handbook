"""D13, Chapter 3, fig:odm-chain-up. A poset with six elements and a chain C = {c1, c2, c3}, and a linear extension
that puts each element of C after every element that is incomparable to it. Checked by a search over all orders: the
list x z c1 y c2 c3 is a linear extension with this property, and the only other one is z x c1 y c2 c3."""

from itertools import permutations

from mhb.figlib import figure

ELEMS = ["c1", "c2", "c3", "x", "y", "z"]
COVERS = [("c1", "c2"), ("c2", "c3"), ("x", "c3"), ("c1", "y"), ("z", "y")]
LESS = set(COVERS)
while True:
    more = {(a, d) for a, b in LESS for c, d in LESS if b == c} - LESS
    if not more:
        break
    LESS |= more
CHAIN = ["c1", "c2", "c3"]
assert all((a, b) in LESS for i, a in enumerate(CHAIN) for b in CHAIN[i + 1:])


def inc(a, b):
    return a != b and (a, b) not in LESS and (b, a) not in LESS


def good(w):
    ext = all(w.index(a) < w.index(b) for a, b in LESS)
    return ext and all(w.index(y) < w.index(c) for c in CHAIN for y in ELEMS if inc(c, y))


GOOD = sorted(" ".join(w) for w in permutations(ELEMS) if good(w))
assert GOOD == ["x z c1 y c2 c3", "z x c1 y c2 c3"]
LIST = "x z c1 y c2 c3".split()

POS = {"c1": (0, 0.0), "c2": (0, 0.9), "c3": (0, 1.8), "x": (-0.9, 0.9), "y": (0.9, 0.9), "z": (1.6, 0.0)}
LAB = {"c1": "c_1", "c2": "c_2", "c3": "c_3", "x": "x", "y": "y", "z": "z"}
SIDE = {"c1": "below", "c2": "left", "c3": "above", "x": "left", "y": "right", "z": "below"}

ALT = ("Left: a poset with six dots. A chain c_1, c_2, c_3 goes straight up in the accent color. A dot x has a line up "
       "to c_3. A dot y is above c_1, and a dot z has a line up to y. Right: a column of six dots, from bottom to top "
       "x, z, c_1, y, c_2, c_3, with c_1, c_2, c_3 in the accent color.")


@figure("d13-odm-chain-up", size=(3.2, 2.3), aspect="equal", alt=ALT)
def chain_up(c):
    for a, b in COVERS:
        on = a in CHAIN and b in CHAIN
        c.segment(POS[a], POS[b], color="accent" if on else "ink", width=1.1 if on else 0.8)
    for e, p in POS.items():
        c.point(p, label=LAB[e], pos=SIDE[e], r=2.4, color="accent" if e in CHAIN else "ink", lcolor="ink")
    x = 2.9
    step = 1.8 / (len(LIST) - 1)
    c.segment((x, 0), (x, 1.8), color="muted", width=0.7)
    for i, e in enumerate(LIST):
        c.point((x, step * i), label=LAB[e], pos="right", r=2.4, color="accent" if e in CHAIN else "ink",
                lcolor="ink")
    c.label((x, -0.5), "L")
