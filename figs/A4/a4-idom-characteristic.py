"""A4, Chapter 3, fig:idom-characteristic. The image of Z in Z/6, in F_7 and in Q.

The unique ring homomorphism from Z sends m to m · 1. In Z/6 and in F_7 the multiples of 1 run round a circle and come
back to 0 after 6 and 7 steps: the characteristics are 6 and 7. In Q they never come back, and the characteristic is
0. In Z/6 the product (2 · 1)(3 · 1) is 0, which no domain allows. The program checks the three facts.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure, style

assert min(m for m in range(1, 20) if m % 6 == 0) == 6 and (2 * 3) % 6 == 0
assert min(m for m in range(1, 20) if m % 7 == 0) == 7

ALT = ("Three panels. Left: six dots on a circle labelled 0 to 5, with arrows from each to the next, for the "
       "multiples of 1 in Z/6; the dots 2 and 3 are marked, since their product is 0. Middle: seven dots on a "
       "circle labelled 0 to 6 with arrows, for F_7. Right: a number line with the integers 0 to 5 as dots and "
       "arrows from each to the next, going on without end, for Q.")


def ring(c, n, marks=()):
    r = 1.0
    pts = [(r * sin(2 * pi * k / n), r * cos(2 * pi * k / n)) for k in range(n)]
    c.circle((0, 0), r, color="light", width=style.GRID)
    for k in range(n):
        p, q = pts[k], pts[(k + 1) % n]
        mid = (0.88 * p[0] + 0.12 * q[0], 0.88 * p[1] + 0.12 * q[1])
        end = (0.12 * p[0] + 0.88 * q[0], 0.12 * p[1] + 0.88 * q[1])
        c.arrow(mid, end, color="accent", width=style.CTRL)
    for k, p in enumerate(pts):
        c.point(p, color="ink", r=2.6 if k in marks else 1.8, hollow=k in marks)
        c.label((1.22 * p[0], 1.22 * p[1]), str(k), pos="center", size="scriptsize")
    c.text((0, -1.62), f"characteristic {n}", size="footnotesize")


@figure("a4-idom-characteristic", size=(FULL, 1.75), panels=3, ratios=(1, 1, 1.6), alt=ALT)
def characteristic(a, b, c):
    ring(a, 6, marks=(2, 3))
    ring(b, 7)
    for k in range(6):
        if k < 5:
            c.arrow((0.55 * k + 0.08, 0.18), (0.55 * (k + 1) - 0.08, 0.18), color="accent", width=style.CTRL)
    c.path([(-0.25, 0), (3.3, 0)], color="muted", width=style.AXIS, arrow="->")
    for k in range(6):
        c.point((0.55 * k, 0), color="ink", r=1.8)
        c.label((0.55 * k, 0), str(k), pos="below", size="scriptsize")
    c.label((3.1, 0.18), r"\cdots", pos="center", size="scriptsize", color="accent")
    c.text((1.5, -1.62), "characteristic 0", size="footnotesize")
