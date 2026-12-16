"""S20, Chapter 9, fig:sqc-volume (03-sqc-telescoping.md).

Two panels with the curve y = x^2 (one unit of y drawn 0.055 high). (a) Bars [k - 1, k] x [0, k^2], k = 1..6: they lie
over the curve from 0 to 6, so P_6 = 91 > 6^3/3 = 72. (b) Bars [k, k + 1] x [0, k^2], k = 1..6: they lie under the
curve from 1 to 7, so P_6 = 91 < 7^3/3, about 114.
"""
from mhb.figlib import FULL, figure

SY = 0.055
n = 6
P6 = sum(k * k for k in range(1, n + 1))
assert P6 == 91 and n ** 3 / 3 == 72 and 91 < 7 ** 3 / 3 < 115


def bars(c, shift):
    for k in range(1, n + 1):
        x0 = k - 1 + shift
        c.region([(x0, 0), (x0 + 1, 0), (x0 + 1, k * k * SY), (x0, k * k * SY)], color="accent", k=0.65,
                 edge="ink", width=0.5)
    c.function(lambda x: x * x * SY, 0, 7, color="ink", width=1.0)
    c.segment((0, 0), (7.4, 0), color="ink", width=0.5)
    for x in range(0, 8):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below", size="footnotesize")


@figure("s20-sqc-volume", size=(FULL, 2.3), panels=2, alt="Two copies of the curve y = x squared from 0 to 7, with six bars of heights 1, 4, 9, 16, 25 and 36 and width 1. On the left the bars stand on the intervals from 0 to 6, and each bar reaches over the curve. On the right the bars stand on the intervals from 1 to 7, and each bar stays under the curve.")
def volume(a, b):
    bars(a, 0)
    a.caption = "$P_6 > \\frac{6^3}{3}$"
    bars(b, 1)
    b.caption = "$P_6 < \\frac{7^3}{3}$"
