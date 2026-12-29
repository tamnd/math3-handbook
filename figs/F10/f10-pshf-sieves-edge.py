"""F10, Chapter 1, fig:pshf-sieves-edge. The five sieves on the object E of the category of graphs.

Each panel shows the two objects V and E with the arrows into E: s and t from V, and the identity 1_E as a loop. The
arrows of the sieve are in the accent color, the others are gray and dashed. A set of arrows into E is a sieve when
it is closed under composition on the right. The only composites into E are f 1_V = f and 1_E f = f, so each set of
arrows from V is a sieve, and a sieve with 1_E has all three arrows. The program lists the subsets of {1_E, s, t} that
are closed and finds five.
"""

import math
from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure

from _pshf import INTO_E, sieves_on_e

# the composites with target E: (f, g) -> fg, for f into E and g into the domain of f
DOM = {"1": "E", "s": "V", "t": "V"}
INTO = {"V": ["1V"], "E": ["1", "s", "t"]}


def comp(f, g):
    if g == "1V" or g == "1":
        return f
    if f == "1":
        return g
    raise ValueError


def closed(S):
    return all(comp(f, g) in S for f in S for g in INTO[DOM[f]])


SIEVES = [frozenset(S) for k in range(4) for S in combinations(INTO_E, k) if closed(set(S))]
assert len(SIEVES) == 5 and set(SIEVES) == set(sieves_on_e())
ORDER = [frozenset(), frozenset("s"), frozenset("t"), frozenset("st"), frozenset("1st")]
assert set(ORDER) == set(SIEVES)
NAMES = [r"$\varnothing$", r"$\{s\}$", r"$\{t\}$", r"$\{s, t\}$", r"all"]

ALT = ("Five small panels in a row. Each has a point V on the left and a point E on the right, two arrows s and t "
       "from V to E, and a loop at E. The marked arrows are: none; s; t; s and t; all three, with the loop.")


def panel(c, S):
    c.point((0.0, 0.0), r=2.0)
    c.point((1.0, 0.0), r=2.0)
    c.label((0.0, 0.0), "V", pos="left", size="footnotesize")
    c.label((1.0, 0.0), "E", pos="right", size="footnotesize")
    for name, bend in (("s", 0.28), ("t", -0.28)):
        col, ds = ("accent", "solid") if name in S else ("muted", "dashed")
        y = 0.16 if bend > 0 else -0.16
        pts = [(0.1, 0.03 * (1 if bend > 0 else -1)), (0.5, y), (0.9, 0.03 * (1 if bend > 0 else -1))]
        c.path(pts, color=col, dash=ds, arrow="->", smooth=True)
        c.label((0.5, y), name, pos="above" if bend > 0 else "below", color=col, size="footnotesize")
    col, ds = ("accent", "solid") if "1" in S else ("muted", "dashed")
    center = np.array([1.0, 0.26])
    ts = np.linspace(-math.pi / 2 + 0.75, 1.5 * math.pi - 0.75, 40)
    c.path([center + 0.17 * np.array([math.cos(x), math.sin(x)]) for x in ts], color=col, dash=ds, arrow="->",
           smooth=True)
    c.label(center + np.array([0.0, 0.17]), r"1_E", pos="above", color=col, size="footnotesize")


@figure("f10-pshf-sieves-edge", size=(FULL, 1.25), panels=5, alt=ALT)
def sieves_edge(*cs):
    for c, S, name in zip(cs, ORDER, NAMES):
        panel(c, S)
        c.caption = name
