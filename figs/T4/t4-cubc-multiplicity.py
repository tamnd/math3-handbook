"""T4, Chapter 1, fig:cubc-multiplicity. Three lines meet y^2 = x^3 + 1.

Putting y = mx + k into y^2 = x^3 + 1 gives a cubic in x whose roots, with multiplicity, are the meeting points. For
y = x + 1 it is x(x + 1)(x - 2); for y = 2x - 1 it is x(x - 2)^2; for y = 1 it is x^3. The program checks the three
factorizations by comparing coefficients.
"""

import math

from mhb.figlib import FULL, figure


def poly(m, k):
    """x^3 + 1 - (mx + k)^2 as coefficients of x^3, x^2, x, 1."""
    return (1, -m * m, -2 * m * k, 1 - k * k)


def from_roots(rs):
    a, b, c = rs
    return (1, -(a + b + c), a * b + a * c + b * c, -a * b * c)


CASES = [((1, 1), (-1, 0, 2)), ((2, -1), (0, 2, 2)), ((0, 1), (0, 0, 0))]
for (m, k), rs in CASES:
    assert poly(m, k) == from_roots(rs)
X0 = -1.0

ALT = ("Three panels, each showing the curve y^2 = x^3 + 1, which starts at (-1, 0) and opens to the right. Left: "
       "the line y = x + 1 crosses the curve at (-1, 0), (0, 1) and (2, 3). Middle: the line y = 2x - 1 touches the "
       "curve at (2, 3) and crosses it at (0, -1). Right: the horizontal line y = 1 touches and crosses the curve at "
       "(0, 1), where the curve changes the way it bends.")

TITLES = [r"y = x + 1", r"y = 2x - 1", r"y = 1"]
MARKS = [[((-1, 0), "above left"), ((0, 1), "above left"), ((2, 3), "left")],
         [((2, 3), "left"), ((0, -1), (0.8, -2.0))],
         [((0, 1), "above left")]]


@figure("t4-cubc-multiplicity", size=(FULL, 2.3), panels=3, aspect="auto", alt=ALT)
def plot(*cs):
    xs = [X0 + (2.75 - X0) * (i / 300) ** 2 for i in range(301)]
    up = [(x, math.sqrt(max(x ** 3 + 1, 0))) for x in xs]
    pts = [(x, -y) for x, y in reversed(up)] + up
    for c, ((m, k), _), title, marks in zip(cs, CASES, TITLES, MARKS):
        c.axes(-1.6, 3.0, -4.8, 4.8, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[-3, 3], over=0.2)
        c.curve(pts, color="accent")
        c.segment((-1.5, m * -1.5 + k), (2.9, m * 2.9 + k), color="ink", width=0.7)
        for p, pos in marks:
            if isinstance(pos, tuple):
                c.point(p, color="ink")
                c.label(pos, f"({p[0]}, {p[1]})", pos="center", size="scriptsize")
            else:
                c.point(p, f"({p[0]}, {p[1]})", pos=pos, color="ink", size="scriptsize")
        c.label((0.7, 5.7), title, pos="center", size="footnotesize")
        c.view(-1.6, 3.2, -4.8, 6.1)
