"""D9, Chapter 4, fig:nstb-nae. The cube {-1,1}^3 of the triples (x_i, y_i, z_i) of one voter: x_i = -1 when the voter
puts a above b, y_i = -1 for b above c, and z_i = -1 for c above a.

The program finds the ranking of each of the six triples that are not all equal, checks that the six rankings are
the six orders of a, b and c, each once, and that the two remaining vertices are the circles. It checks that each
of the six edges at a hollow vertex ends at a ranking.
"""

from itertools import permutations, product

from mhb.figlib import figure, style

PTS = list(product([1, -1], repeat=3))
PAIRS = (("a", "b"), ("b", "c"), ("c", "a"))


def ranking(t):
    """The order of a, b and c whose pair votes are t, or None for a circle."""
    for r in permutations("abc"):
        if all((t[k] == -1) == (r.index(u) < r.index(w)) for k, (u, w) in enumerate(PAIRS)):
            return r
    return None


RANK = {t: ranking(t) for t in PTS}
CIRCLES = [t for t in PTS if RANK[t] is None]
assert CIRCLES == [(1, 1, 1), (-1, -1, -1)]
assert sorted(r for r in RANK.values() if r) == sorted(permutations("abc"))
EDGES = [(x, x[:i] + (-x[i],) + x[i + 1:]) for x in PTS for i in range(3) if x[i] == 1]
assert all(RANK[y] is not None for x, y in EDGES if x in CIRCLES) and all(
    RANK[x] is not None for x, y in EDGES if y in CIRCLES)


def P(x):
    """Oblique view: x_i to the right, y_i up, z_i into the page."""
    return (1.25 * x[0] + 0.55 * x[2], 1.05 * x[1] + 0.4 * x[2])


POS = {(1, 1, 1): 30, (-1, 1, 1): 150, (1, -1, 1): 330, (-1, -1, 1): 150,
       (1, 1, -1): 330, (-1, 1, -1): 150, (1, -1, -1): 330, (-1, -1, -1): 210}

ALT = ("A cube drawn in perspective. Two opposite corners, (1, 1, 1) at the back top right and (-1, -1, -1) at the "
       "front bottom left, are hollow dots labelled circle. The other six corners are filled dots, each labelled "
       "with one ranking of a, b and c, such as a > b > c at the corner (-1, -1, 1).")


@figure("d9-nstb-nae", size=(3.4, 2.4), alt=ALT)
def nae(c):
    for x, y in EDGES:
        c.segment(P(x), P(y), color="muted", width=style.CTRL)
    for t in PTS:
        r = RANK[t]
        c.point(P(t), color="ink" if r else "accent", hollow=r is None, r=2.8)
        if r:
            c.label(P(t), r" > ".join(r), pos=POS[t], gap=4.0, size="footnotesize")
        else:
            c.label(P(t), "circle", pos=POS[t], gap=4.0, size="footnotesize", math=False)
