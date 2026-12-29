"""F10, Chapter 5, fig:etop-slice-power. The power object of a family over three points.

The family p: X -> B = {0, 1, 2} has the fibers {a}, {b, c} and {d, e}. In Set/B the power object of p has the
subsets of each fiber as its fiber. The program computes these subsets and checks that the fiber over b has
2^{|X_b|} members, so 2, 4 and 4.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

FIBERS = {0: ["a"], 1: ["b", "c"], 2: ["d", "e"]}
POWER = {k: [s for n in range(len(v) + 1) for s in combinations(v, n)] for k, v in FIBERS.items()}
assert [len(POWER[k]) for k in FIBERS] == [2, 4, 4]
assert all(len(POWER[k]) == 2 ** len(v) for k, v in FIBERS.items())


def name(s):
    return "\\varnothing" if not s else "\\{" + ",".join(s) + "\\}"


ALT = ("Three columns over the points 0, 1, 2 of B at the bottom. Above each base point are the points of the fiber "
       "of X: a over 0, b and c over 1, d and e over 2. Higher up, separated by a line, are the subsets of each "
       "fiber: the empty set and {a} over 0, and four subsets over 1 and over 2.")


@figure("f10-etop-slice-power", size=(FULL * 0.75, 2.6), alt=ALT)
def slice_power(c):
    c.view(-1.2, 5.6, -0.5, 6.0)
    xs = {k: 1.0 + 2.0 * k for k in FIBERS}
    for k in FIBERS:
        x = xs[k]
        c.point((x, 0.0), label=str(k), pos="below")
        c.segment((x, 0.35), (x, 5.6), color="muted", width=0.4, dash="dotted")
        for i, pt in enumerate(FIBERS[k]):
            c.point((x, 0.9 + 0.6 * i), label=pt, pos="right", color="accent")
        for i, s in enumerate(POWER[k]):
            c.label((x, 2.6 + 0.75 * i), name(s), pos="center", size="footnotesize", halo=True)
    c.segment((-0.2, 2.15), (5.4, 2.15), color="muted", width=0.5)
    c.segment((-0.2, 0.45), (5.4, 0.45), color="muted", width=0.5)
    c.label((-0.7, 0.0), "B", pos="center")
    c.label((-0.7, 1.2), "X", pos="center")
    c.label((-0.7, 3.8), "PX", pos="center")
