"""A10, Chapter 6, fig:grco-complements. Two complements of the rotations in D_3 = Z/3 x C_2.

The program checks with permutations of the corners that (2, s) is the reflection r^2 s, that it is r s r^-1, and that
its axis is the image of the axis of s under r.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

N = 3
r = tuple((i + 1) % N for i in range(N))                 # the corner i has the angle 90 + 120 i degrees
s = tuple((-i) % N for i in range(N))                    # the reflection in the vertical axis fixes the corner 0
mul = lambda p, q: tuple(p[q[i]] for i in range(N))
rinv = mul(r, r)
t = mul(mul(r, r), s)
assert t == mul(mul(r, s), rinv) and s[0] == 0 and t[r[0]] == r[0]
assert mul(mul(s, r), s) == rinv                          # s acts by -1

ALT = ("Two equal triangles with the corners 0, 1, 2. Left: a colored dashed vertical axis through the corner 0. The "
       "corners 1 and 2 are exchanged. The complement consists of 1 and s, and f of s is 0. Right: a colored dashed "
       "axis through the corner 1. The corners 0 and 2 are exchanged. The complement consists of 1 and r squared s, "
       "and f of s is 2. An arrow with the name r leads from left to right.")


@figure("a10-grco-complements", size=(FULL, 2.55), alt=ALT)
def complements(c):
    R = 1.5
    for ox, g, fix, name, val in ((0.0, s, 0, "s", 0), (6.2, t, 1, "r^2s", 2)):
        ang = [90 + 120 * i for i in range(N)]
        p = [(ox + R * cos(a * pi / 180), R * sin(a * pi / 180)) for a in ang]
        c.polygon(p, color="ink", width=0.9)
        u = (cos(ang[fix] * pi / 180), sin(ang[fix] * pi / 180))
        c.segment((ox - 1.35 * u[0], -1.35 * u[1]), (ox + 2.05 * u[0], 2.05 * u[1]), color="accent", width=1.0,
                  dash="dashed")
        c.label((ox + 2.05 * u[0], 2.05 * u[1]), name, pos=ang[fix], color="accent")
        i, j = [k for k in range(N) if g[k] != k]
        inner = [(ox + 0.6 * (p[k][0] - ox), 0.6 * p[k][1]) for k in (i, j)]
        c.arrow(inner[0], inner[1], color="accent", width=0.7, both=True)
        for k in range(N):
            side = ang[k] + (38 if k == fix else 0)
            c.point(p[k], str(k), pos=side, r=2.2)
        c.label((ox, -1.55), rf"\{{1, {name}\}}, \quad f(s) = {val}", pos="center")
    c.arrow((2.35, 0.5), (3.55, 0.5), color="ink", width=0.9)
    c.label((2.95, 0.5), "r", pos="above")
