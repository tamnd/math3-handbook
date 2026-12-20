"""D2, Chapter 9, fig:mob-recursion. The values mu(0, t) on a poset with six elements, found from the bottom up.

The method: the poset has the bottom 0, three atoms a, b, c, an element d above a and b, and a top above d and c.
The program computes mu(0, t) by eq:mob-recursion in three steps (the atoms, then d, then the top) and checks the
values -1, -1, -1, 1 and 1. In each panel the coloured region holds the elements s with 0 <= s < t for the new t.
"""

import math

from mhb.figlib import FULL, figure, style

POS = {"0": (0, 0), "a": (-1, 1), "b": (0, 1), "c": (1, 1), "d": (-0.5, 2), "1": (0, 3)}
COVERS = [("0", "a"), ("0", "b"), ("0", "c"), ("a", "d"), ("b", "d"), ("d", "1"), ("c", "1")]


def below(t):
    out = {t}
    for s, u in COVERS:
        if u == t:
            out |= below(s)
    return out


MU = {"0": 1}
STEPS = [["a", "b", "c"], ["d"], ["1"]]
for step in STEPS:
    for t in step:
        MU[t] = -sum(MU[s] for s in below(t) - {t})
assert [MU[x] for x in "abcd1"] == [-1, -1, -1, 1, 1]

NAME = {"0": r"\hat{0}", "1": r"\hat{1}", "a": "a", "b": "b", "c": "c", "d": "d"}
NPOS = {"0": "below", "a": "below left", "b": "below right", "c": "below right", "d": "left", "1": "left"}
MPOS = {"0": "left", "a": "above left", "b": "above right", "c": "above right", "d": "above left", "1": "right"}


def hull(names, r=0.32, n=24):
    """The convex hull of discs of radius r around the named elements: a region with round corners."""
    pts = [(POS[x][0] + r * math.cos(2 * math.pi * k / n), POS[x][1] + r * math.sin(2 * math.pi * k / n))
           for x in names for k in range(n)]
    pts = sorted(set(pts))

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


REGION = [hull(sorted(below(step[0]) - {step[0]})) for step in STEPS]
assert all(below(t) - {t} == below(step[0]) - {step[0]} for step in STEPS for t in step)

ALT = ("Three copies of a Hasse diagram with six elements: a bottom, three atoms a, b, c, an element d above a and "
       "b, and a top above d and c. In the first copy the bottom has the value 1 and is shaded, and the atoms get "
       "minus 1. In the second the shaded region holds the bottom, a and b, and d gets 1. In the third the shaded "
       "region holds everything but the top, and the top gets 1.")


@figure("d2-mob-recursion", size=(FULL * 0.8, 1.9), alt=ALT)
def recursion(c):
    known = {"0"}
    for k, step in enumerate(STEPS):
        dx = 3.6 * k
        c.region([(x + dx, y) for x, y in REGION[k]], color="series1", k=style.REGION)
        for s, u in COVERS:
            c.segment((POS[s][0] + dx, POS[s][1]), (POS[u][0] + dx, POS[u][1]), color="muted", width=style.CTRL)
        for x, (px, py) in POS.items():
            new = x in step
            c.point((px + dx, py), color="series2" if new else "ink", r=2.2 if new else 1.7)
            c.label((px + dx, py), NAME[x], pos=NPOS[x], size="scriptsize")
            if x in known or new:
                c.label((px + dx, py), str(MU[x]), pos=MPOS[x], size="scriptsize",
                        color="series2" if new else "ink")
        known |= set(step)
        c.text((dx, -0.75), f"step {k + 1}", size="footnotesize")
