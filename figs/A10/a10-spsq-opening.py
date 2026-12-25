"""A10, Chapter 8, fig:spsq-opening. A complex with three layers and the parts of its differential.

The program finds the pages by linear algebra over the rationals: the number of classes left after each round, and the two
classes that survive.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

X = ["x_0", "x_0'", "x_1", "x_2"]
Y = ["y_0", "y_1", "y_1'", "y_2"]
D = {"x_0": ["y_1", "y_2"], "x_0'": ["y_1'"], "x_1": ["y_1"], "x_2": []}


def layer(v):
    return int(v[2])


def rank(rows):
    m, r = [[Fraction(x) for x in row] for row in rows], 0
    for col in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][col]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(len(m)):
            if i != r:
                f = m[i][col] / m[r][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


def left(r):
    """The number of classes on page r: an elimination with later layers first removes the pairs with a fall below r."""
    order = sorted(Y, key=lambda y: -layer(y))
    stored, gone = {}, 0
    for x in sorted(X, key=lambda x: -layer(x)):
        w = [Fraction(y in D[x]) for y in order]
        while any(w):
            t = max(i for i in range(4) if w[i])
            if t not in stored:
                stored[t] = w
                gone += 2 * (layer(order[t]) - layer(x) < r)
                break
            w = [a - w[t] / stored[t][t] * b for a, b in zip(w, stored[t])]
    return 8 - gone


assert [left(r) for r in range(4)] == [8, 6, 4, 2]
assert rank([[y in D[x] for y in Y] for x in X]) == 3 and D["x_2"] == [] and all("y_0" not in v for v in D.values())

ALT = ("Three horizontal bands for the layers p equal to 0, 1 and 2, from top to bottom. On the left are the basis elements "
       "of degree 0: x 0 and x 0 prime in the top band, x 1 in the middle, x 2 at the bottom. On the right are those of "
       "degree 1: y 0 in the top band, y 1 and y 1 prime in the middle, y 2 at the bottom. A gray arrow goes from x 1 to "
       "y 1 inside its band. Black arrows go from x 0 to y 1 and from x 0 prime to y 1 prime, one band down. A colored "
       "arrow goes from x 0 to y 2, two bands down. The dots x 2 and y 0 are hollow and have no arrows.")

AT = {"x_0": (2.4, 4.3), "x_0'": (2.4, 3.6), "x_1": (2.4, 2.3), "x_2": (2.4, 0.3),
      "y_0": (7.4, 3.95), "y_1": (7.4, 2.3), "y_1'": (7.4, 1.6), "y_2": (7.4, 0.3)}


@figure("a10-spsq-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    for p, (lo, hi) in enumerate(((3.2, 4.7), (1.2, 2.7), (-0.2, 0.8))):
        c.region([(0.6, lo), (9.2, lo), (9.2, hi), (0.6, hi)], color="ink", k=0.93)
        c.label((0.5, (lo + hi) / 2), f"p = {p}", pos="left", size="footnotesize")
    for x in X:
        for y in D[x]:
            fall = layer(y) - layer(x)
            (a, b), (u, v) = AT[x], AT[y]
            f = 0.13 / ((u - a) ** 2 + (v - b) ** 2) ** 0.5
            c.arrow((a + f * (u - a), b + f * (v - b)), (u - f * (u - a), v - f * (v - b)),
                    color=("muted", "ink", "accent")[fall], width=1.2 if fall == 2 else 0.8)
    for v in X + Y:
        c.point(AT[v], v, pos="left" if v in X else "right", r=2.4, hollow=v in ("x_2", "y_0"), size="small")
    c.label((2.4, 5.1), "C^0", pos="center")
    c.label((7.4, 5.1), "C^1", pos="center")
