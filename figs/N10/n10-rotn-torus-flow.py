"""N10, Chapter 6, fig:rotn-torus-flow. The linear flow x' = 1, y' = alpha on the torus R^2 / Z^2 for the golden
ratio alpha = (sqrt 5 - 1)/2, and its section x = 0, on which the first return map is the rotation R_alpha.

Panel (a) draws the orbit of (0, 0) for 0 <= t <= 8 on the unit square, cut where it crosses the top side. Panel (b)
puts y_n = n alpha mod 1, n <= 8, on the circle. The program checks that the orbit crosses the left side at the y_n,
and that the closest returns to 0, the n with ||n alpha|| < ||j alpha|| for 1 <= j < n, are 1, 2, 3, 5, 8.
"""

import math

from n10rotn import GOLDEN

from mhb.figlib import FULL, figure, style

T = 8
SEGS = []
for n in range(T):
    y0 = (n * GOLDEN) % 1
    y1 = y0 + GOLDEN
    if y1 <= 1:
        SEGS.append([(0, y0), (1, y1)])
    else:
        xc = (1 - y0) / GOLDEN
        SEGS += [[(0, y0), (xc, 1)], [(xc, 0), (1, y1 - 1)]]
YS = [(n * GOLDEN) % 1 for n in range(T + 1)]
assert all(abs(s[0][1] - YS[n]) < 1e-12 for n, s in enumerate(s for s in SEGS if s[0][0] == 0))


def dist(x):
    return min(x % 1, 1 - x % 1)


CLOSE = [n for n in range(1, T + 1) if all(dist(n * GOLDEN) < dist(j * GOLDEN) for j in range(1, n))]
assert CLOSE == [1, 2, 3, 5, 8], CLOSE

ALT = ("Two panels. Left: the unit square crossed by parallel straight segments of slope about 0.62, the pieces of "
       "one line that wraps around; dots on the left side mark where the line enters it. Right: a circle with nine "
       "dots numbered 0 to 8; the dots 1, 2, 3, 5 and 8 come closer and closer to the dot 0 at the right.")


@figure("n10-rotn-torus-flow", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def torus_flow(a, b):
    a.view(-0.22, 1.08, -0.08, 1.08)
    a.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=style.CONSTR, closed=True)
    for s in SEGS:
        a.path(s, color="accent", width=style.VECTOR)
    for n, y in enumerate(YS[:T]):
        a.point((0, y), color="ink", r=1.4)
        a.label((0, y), f"y_{n}", pos="left", size="footnotesize")
    a.caption = "the orbit on the torus"
    b.view(-1.45, 1.45, -1.45, 1.45)
    b.circle((0, 0), 1, color="muted", width=style.CONSTR)
    for n, y in enumerate(YS):
        t = 2 * math.pi * y
        u = (math.cos(t), math.sin(t))
        b.point(u, color="accent" if n in CLOSE or n == 0 else "ink", r=1.8 if n in CLOSE or n == 0 else 1.3)
        b.label((1.24 * u[0], 1.24 * u[1]), str(n), pos="center", size="footnotesize")
    b.caption = "the section $x = 0$"
