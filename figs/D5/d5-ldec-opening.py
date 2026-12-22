"""D5, Chapter 13, fig:ldec-opening. The radius of the Guruswami-Sudan algorithm for RS_32[32, 4] and r = 1 to 17.

The program computes the least D with more than n r (r + 1)/2 monomials of weighted degree at most D, and the radius
n - floor(D/r) - 1. The lines are the unique decoding radius 14 and 32 - sqrt(96) = 22.2.
"""

from math import sqrt

from mhb.figlib import FULL, figure, tint


def count(d, k):
    m = d // (k - 1)
    return (m + 1) * (d + 1) - (k - 1) * m * (m + 1) // 2


def radius(n, k, r):
    d = 0
    while count(d, k) <= n * r * (r + 1) // 2:
        d += 1
    return n - d // r - 1


E = [radius(32, 4, r) for r in range(1, 18)]
assert E == [19, 20] + [21] * 14 + [22]
TOP = 32 - sqrt(96)
assert 22.2 < TOP < 22.21 and (32 - 4) // 2 == 14

ALT = ("A bar chart with r = 1 to 17 across and the number of corrected errors upward. The bars have the heights 19, 20, "
       "then 21 fourteen times, and 22 at r = 17. A dashed line at 14 lies below all tops, and a solid line at 22.2 lies "
       "just above the last bar.")


@figure("d5-ldec-opening", size=(FULL * 0.85, 2.8), aspect="auto", alt=ALT)
def draw(c):
    for r, e in enumerate(E, 1):
        c.polygon([(r - 0.33, 0), (r + 0.33, 0), (r + 0.33, e), (r - 0.33, e)], fill=tint("accent", 0.65),
                  color="accent", width=0.6)
        c.label((r, -0.3), str(r), pos="below", size="scriptsize", color="muted")
    for e in (0, 5, 10, 15, 20):
        c.label((0.3, e), str(e), pos="left", size="scriptsize", color="muted")
    for e in (19, 20, 21, 22):
        r = E.index(e) + 1
        c.label((r, e - 0.2), str(e), pos="below", size="scriptsize")
    c.segment((0.4, 0), (17.7, 0), color="ink", width=0.7)
    c.segment((0.4, 14), (17.7, 14), color="ink", width=1.0, dash="dashed")
    c.segment((0.4, TOP), (17.7, TOP), color="ink", width=1.0)
    c.label((17.7, 14), "14", pos="right", size="footnotesize")
    c.label((17.7, TOP), "22.2", pos="right", size="footnotesize")
    c.label((18.1, -0.3), "r", pos="below", size="footnotesize")
    c.text((0.4, 24.4), "errors", pos="right", size="footnotesize")
