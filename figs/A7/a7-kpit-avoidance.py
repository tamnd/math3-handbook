"""A7, Chapter 7, fig:kpit-avoidance. Prime avoidance: an ideal inside a union of three primes lies in one of them.

Left: an ideal I that meets three primes p_1, p_2, p_3 and is not inside their union, with an element a of I that
avoids all three. Right: an ideal I inside p_2. The program checks prime avoidance in Z for the primes 2, 3, 5: an
ideal (n) with n from 1 to 300 lies in (2) u (3) u (5), tested on its first 60 multiples, exactly when 2, 3 or 5
divides n, that is, when (n) lies in one of the three primes.
"""

import math

from mhb.figlib import WIDE, figure

P = (2, 3, 5)
for n in range(1, 301):
    inside_union = all(any(n * k % p == 0 for p in P) for k in range(1, 61))
    assert inside_union == any(n % p == 0 for p in P)

ALT = ("Two panels. In each, three overlapping ellipses labelled p_1, p_2, p_3. Left: a shaded disc I overlaps all "
       "three and pokes out of their union, with a dot a in the part outside. Right: a smaller shaded disc I sits "
       "inside the ellipse p_2.")

CENTRES = [(-0.75, 0.25), (0.0, -0.35), (0.75, 0.25)]


def ellipse(c0, rx, ry, rot, n=72):
    pts = []
    for k in range(n):
        t = 2 * math.pi * k / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((c0[0] + x * math.cos(rot) - y * math.sin(rot), c0[1] + x * math.sin(rot) + y * math.cos(rot)))
    return pts


def primes(c):
    for k, (cen, rot) in enumerate(zip(CENTRES, (0.5, 0.0, -0.5))):
        c.path(ellipse(cen, 0.7, 0.45, rot), color="muted", width=0.7, closed=True)
    c.label((-1.42, 0.0), r"\mathfrak{p}_1", pos="left", size="small")
    c.label((0.72, -0.62), r"\mathfrak{p}_2", pos="right", size="small")
    c.label((1.42, 0.0), r"\mathfrak{p}_3", pos="right", size="small")


@figure("a7-kpit-avoidance", size=(WIDE * 0.75, 1.9), panels=2, alt=ALT)
def avoidance(left, right):
    primes(left)
    left.region(ellipse((0.0, 0.45), 0.55, 0.55, 0.0), color="accent", k=0.75, edge="accent")
    left.label((0.0, 0.45), "I", pos="center", size="small", color="accent")
    left.point((0.0, 0.88), "a", pos="above", color="ink")
    primes(right)
    right.region(ellipse((0.0, -0.35), 0.3, 0.22, 0.0), color="accent", k=0.75, edge="accent")
    right.label((0.0, -0.35), "I", pos="center", size="small", color="accent")
