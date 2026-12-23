"""T5, Chapter 5, fig:lext-newton-polygon. The Newton polygon of x^3 + 2x^2 + 2x + 8 over Q_2.

The program computes the orders of the coefficients and the lower hull.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

G = [8, 2, 2, 1]


def order(n):
    k = 0
    while n % 2 == 0:
        n, k = n // 2, k + 1
    return k


def hull(points):
    out = []
    for c in points:
        while len(out) >= 2:
            a, b = out[-2], out[-1]
            if (b[1] - a[1]) * (c[0] - a[0]) < (c[1] - a[1]) * (b[0] - a[0]):
                break
            out.pop()
        out.append(c)
    return out


POINTS = [(i, order(a)) for i, a in enumerate(G)]
VERTICES = hull(POINTS)
assert POINTS == [(0, 3), (1, 1), (2, 1), (3, 0)] and VERTICES == [(0, 3), (1, 1), (3, 0)]
SLOPES = [Fraction(b[1] - a[1], b[0] - a[0]) for a, b in zip(VERTICES, VERTICES[1:])]
assert SLOPES == [-2, Fraction(-1, 2)]

ALT = ("A plane with the four points (0, 3), (1, 1), (2, 1) and (3, 0). A line with a corner at (1, 1) joins (0, 3) and "
       "(3, 0) through (1, 1). Its first side has slope -2 and its second side slope -1/2. The point (2, 1) is above it.")


@figure("t5-lext-newton-polygon", size=(FULL * 0.75, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.7, 4.3, -0.65, 3.75)
    c.polygon([(0, 3.45)] + VERTICES + [(3, 3.45)], color=None, fill=tint("accent", 0.88))
    c.axes(0, 3.6, 0, 3.4, xlabel="i", ylabel="v(a_i)", xticks=[1, 2, 3], yticks=[1, 2, 3])
    c.polyline(VERTICES, color="accent", width=1.8)
    for p in POINTS:
        if p in VERTICES:
            c.point(p, color="accent", r=2.8)
        else:
            c.point(p, color="ink", hollow=True, r=2.6)
    c.label((0.55, 2.1), r"\text{slope } {-2}", pos="right", size="footnotesize")
    c.label((2.12, 0.55), r"\text{slope } {-\frac12}", pos="above right", size="footnotesize")
