"""D1, Chapter 4, fig:dirichlet-circle. The fractional parts of k pi for k = 0, ..., 7 on a circle of length 1.

The circle has length 1, with 0 at the top and the numbers growing clockwise. The eight points k pi - floor(k pi) carry
their k. Ticks cut the circle into the eight arcs [j/8, (j+1)/8). The points for k = 0 and k = 7 are in the accent colour:
they are the closest pair, at distance |7 pi - 22| < 1/8 along the circle, and they give 22/7. The method: the
program computes the points, sorts them around the circle, finds the shortest of the eight gaps, checks that it is
at most 1/8 and that it joins k = 0 and k = 7, and checks |7 pi - 22| = 0.00885 to five places.
"""

from math import cos, floor, pi, radians, sin

from mhb.figlib import FULL, figure

N = 7
X = {k: k * pi - floor(k * pi) for k in range(N + 1)}
ORDER = sorted(X, key=X.get)
GAPS = [((X[ORDER[(i + 1) % (N + 1)]] - X[ORDER[i]]) % 1, ORDER[i], ORDER[(i + 1) % (N + 1)]) for i in range(N + 1)]
assert abs(sum(g for g, _, _ in GAPS) - 1) < 1e-12
G, KA, KB = min(GAPS)
assert G <= 1 / (N + 1) and {KA, KB} == {0, 7}
assert round(abs(7 * pi - 22), 5) == 0.00885

ALT = ("A circle with eight dots labelled 0 to 7, the fractional parts of k times pi, placed clockwise from the top "
       "at the fractions 0, 0.14, 0.28, 0.42, 0.57, 0.71, 0.85 and 0.99 of a turn. Eight short ticks cut the "
       "circle into eight equal arcs. The dots 0 and 7 are highlighted; they sit close together on either side of "
       "the top.")

R = 1.05


def at(x, r=R):
    a = radians(90 - 360 * x)
    return (r * cos(a), r * sin(a))


@figure("d1-dirichlet-circle", size=(FULL * 0.5, 2.6), alt=ALT)
def circle(c):
    c.circle((0, 0), R, color="ink", width=0.7)
    for j in range(N + 1):
        c.segment(at(j / (N + 1), R - 0.09), at(j / (N + 1), R + 0.09), color="muted", width=0.6)
    c.arc((0, 0), R, 90, 90 + 360 * (1 - X[7]), color="accent", width=2.0)
    for k, x in X.items():
        hot = k in (0, 7)
        c.point(at(x), r=2.4, color="accent" if hot else "ink")
        nudge = {0: 0.025, 7: -0.025}.get(k, 0)  # keep the labels of the close pair apart
        c.label(at(x + nudge, R + 0.22), str(k), pos="center", size="footnotesize")
