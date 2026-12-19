"""S24, Chapter 7, fig:plr-limacon (03-plr-curves.md).

The limacon r = 1 + 2 cos theta. The outer loop comes from -2 pi/3 <= theta <= 2 pi/3, where r >= 0; the inner loop
(ink, darker) from 2 pi/3 <= theta <= 4 pi/3, where r <= 0. The table point (-1, pi) is the Cartesian point (1, 0).
"""
import math

from mhb.figlib import figure


def pt(t):
    r = 1 + 2 * math.cos(t)
    return (r * math.cos(t), r * math.sin(t))


assert all(1 + 2 * math.cos(2 * math.pi / 3 + 0.01 * i) <= 1e-12 for i in range(1, 209))
assert abs(pt(math.pi)[0] - 1) < 1e-12

ALT = ("Axes with a curve that has a large outer loop through (3, 0), (0, 1) and (0, -1), and a small inner loop "
       "between the pole and the point (1, 0). The inner loop is drawn darker, and the point (1, 0) on it is marked.")


@figure("s24-plr-limacon", size=(3.0, 2.4), aspect="equal", alt=ALT)
def limacon(c):
    c.axes(-0.8, 3.8, -1.6, 1.6, xticks=(1, 2, 3), xticklabels=("", "2", ""), yticks=(-1, 1), zero="")
    # the 1 and the 3 go right of the loops; the 0 goes left of the pole, below the axis
    c.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    c.label((3, 0), "3", pos="below right", size="footnotesize", gap=2.6)
    c.label((0, 0), "0", pos=215, size="footnotesize", gap=7)
    n = 300
    a, b = 2 * math.pi / 3, 4 * math.pi / 3
    c.curve([pt(-a + 2 * a * i / n) for i in range(n + 1)])
    c.curve([pt(a + (b - a) * i / n) for i in range(n + 1)], color="ink")
    c.point((1, 0), r"(-1, \pi)", pos="above right", size="footnotesize")
