"""N5, Chapter 4, fig:cif-cycle.

A cycle in a region with two holes. The region U is the disc |z| < 2.5 without the closed discs of radius 0.3 about
-1 and 1. The cycle is Gamma = C(0, 2) - C(-1, 0.6) - C(1, 0.6): the large circle counterclockwise and the two small
circles clockwise. Its index is 1 on the shaded set, 0 inside the small circles (so at each hole) and 0 outside the
large circle. So n(Gamma, a) = 0 for each a off U, and the general theorem applies to Gamma.

The method: the program computes the index at sample points as the sum of the indices of the three circles and
checks the values 1, 0 and 0.
"""

from mhb.figlib import FULL, figure

CIRCLES = (((0, 0), 2.0, 1), ((-1, 0), 0.6, -1), ((1, 0), 0.6, -1))


def index(p):
    return sum(s for (c, r, s) in CIRCLES if (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2 < r * r)


assert index((0, 1.5)) == 1 and index((0, 0)) == 1
assert index((-1, 0)) == 0 and index((1.2, 0.1)) == 0 and index((3, 0)) == 0
ALT = ("A large circle with arrows running counterclockwise, and inside it two smaller circles with arrows running "
       "clockwise. Each small circle surrounds a grey hole. The ring between the large circle and the small circles is "
       "shaded and marked with the index 1; the inside of each small circle and the outside of the large one are "
       "marked 0.")


def ring(c, r, n=90):
    import math
    return [(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


@figure("n5-cif-cycle", size=(FULL * 0.55, 2.4), alt=ALT)
def cycle(c):
    c.view(-2.8, 2.8, -2.6, 2.6)
    c.region(ring((0, 0), 2.0), color="series1")
    for cen in ((-1, 0), (1, 0)):
        c.region(ring(cen, 0.6), color="white", k=0.0)
        c.region(ring(cen, 0.3), color="muted", k=0.6, edge="muted")
    c.circle((0, 0), 2.5, color="muted", width=0.5, dash="dashed")
    c.circle((0, 0), 2.0, color="series1", width=1.0)
    c.arrow((0.05, -2.0), (0.06, -2.0), color="series1")
    c.arrow((-0.05, 2.0), (-0.06, 2.0), color="series1")
    for cen in ((-1, 0), (1, 0)):
        c.circle(cen, 0.6, color="series2", width=1.0)
        c.arrow((cen[0] - 0.05, 0.6), (cen[0] + 0.05, 0.6), color="series2")
        c.arrow((cen[0] + 0.05, -0.6), (cen[0] - 0.05, -0.6), color="series2")
    c.label((0, 1.2), "1", size="scriptsize")
    c.label((0, -1.2), "1", size="scriptsize")
    c.label((-2.25, 1.6), "0", size="scriptsize")
    c.label((-1, 0), "0", pos="center", size="scriptsize")
    c.label((1, 0), "0", pos="center", size="scriptsize")
    c.label((2 ** 0.5, 2 ** 0.5), "C(0, 2)", pos="below left", size="scriptsize")
