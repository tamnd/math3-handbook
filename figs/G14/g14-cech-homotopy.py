"""G14, Chapter 2, fig:cech-homotopy. The standard complex for three elements after f_1 is inverted.

The terms are the subsets of {1, 2, 3}. The program checks that S -> S without 1 pairs all terms, that a pair has the
same localization once f_1 is inverted, and that the partner has one degree less.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

SETS = [frozenset(s) for r in range(4) for s in combinations((1, 2, 3), r)]
PAIRS = [(s, s - {1}) for s in SETS if 1 in s]
assert {s for p in PAIRS for s in p} == set(SETS) and len(PAIRS) == 4
assert all(s | {1} == t | {1} and len(t) == len(s) - 1 for s, t in PAIRS)

ALT = ("Four columns for the degrees -1, 0, 1 and 2. The upper terms have the index 1: M_{f_1} in degree 0, "
       "M_{f_1f_2} and M_{f_1f_3} in degree 1, M_{f_1f_2f_3} in degree 2. The lower terms do not: M in degree -1, "
       "M_{f_2} and M_{f_3} in degree 0, M_{f_2f_3} in degree 1. An arrow h goes from each "
       "upper term back by one degree to the lower term with the same value.")
DX = 3.3
Y = {(1,): 2.6, (1, 2): 3.1, (1, 3): 2.1, (1, 2, 3): 2.6, (): 0.5, (2,): 1.0, (3,): 0.0, (2, 3): 0.5}


def place(s):
    return ((len(s) - 1) * DX, Y[tuple(sorted(s))])


def name(s):
    return "M" if not s else "M_{" + "".join(f"f_{i}" for i in sorted(s)) + "}"


@figure("g14-cech-homotopy", size=(FULL, 2.2), alt=ALT)
def homotopy(c):
    for p in range(-1, 3):
        c.label((p * DX, 3.95), str(p), pos="center", color="muted", size="small")
    c.label((-1.55 * DX, 3.95), "p", pos="center", color="muted", size="small")
    for k, (s, t) in enumerate(PAIRS):
        color = f"series{k + 1}"
        for z in (s, t):
            c.label(place(z), name(z), pos="center", color=color)
        (x, y), (u, v) = place(s), place(t)
        c.arrow((x - 0.42, y - 0.3), (u + 0.42, v + 0.3), color=color, width=1.0)
        c.label((0.5 * (x + u), 0.5 * (y + v)), "h", pos="above left", color=color, size="small", gap=1.0)
    c.label((-1.55 * DX, 2.6), r"1 \in S", pos="center", size="small")
    c.label((-1.55 * DX, 0.5), r"1 \notin S", pos="center", size="small")
