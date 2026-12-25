"""T2, Chapter 8, fig:qfld-shapes. The three classes of discriminant -23 as points and as lattices.

The program lists the reduced forms of discriminant -23, checks that there are three, and that their roots lie in the
region |Re t| <= 1/2, |t| >= 1. It checks that the reflection in the vertical axis carries the lattice of [2, 1, 3] to
that of [2, -1, 3], and that of [1, 1, 6] to itself.
"""

import math

from mhb.figlib import FULL, figure

D = -23
FORMS = [(a, b, (b * b - D) // (4 * a)) for a in range(1, 4) for b in range(-a + 1, a + 1)
         if (b * b - D) % (4 * a) == 0 and (b * b - D) // (4 * a) >= a]
FORMS = [f for f in FORMS if not (f[0] == f[2] and f[1] < 0)]
assert sorted(FORMS) == [(1, 1, 6), (2, -1, 3), (2, 1, 3)]
FORMS = [(1, 1, 6), (2, 1, 3), (2, -1, 3)]
H = math.sqrt(-D)
TAU = {f: (-f[1] / (2 * f[0]), H / (2 * f[0])) for f in FORMS}
assert all(abs(t[0]) <= 0.5 and math.hypot(*t) >= 1 for t in TAU.values())
XM, YM = 1.55, 2.6


def lattice(f):
    """Points as (x, y) with x in units of 1/(2a) and y in units of sqrt(23)/(2a)."""
    a, b, _ = f
    return {(2 * a * m - b * n, n) for n in range(-3, 4) for m in range(-6, 7)}


def inner(s, a):
    return {(x, n) for x, n in s if abs(x) <= 2 * a * 3}


for f, g in (((2, 1, 3), (2, -1, 3)), ((1, 1, 6), (1, 1, 6))):
    assert {(-x, n) for x, n in inner(lattice(f), f[0])} == inner(lattice(g), f[0])

ALT = ("Four panels. The first shows the region above the unit circle between the lines at -1/2 and 1/2, with one point "
       "high on the left border and two points lower down, at the same height left and right of the middle, with the "
       "letters b, c and d. The other three show the lattices of these points. The first lattice has rows far apart, "
       "and the other two are mirror images of each other.")


@figure("t2-qfld-shapes", size=(FULL, 2.9), panels=4, ratios=(0.72, 1, 1, 1), alt=ALT)
def plot(*cs):
    c = cs[0]
    top = 2.9
    arch = [(math.cos(t * math.pi / 180), math.sin(t * math.pi / 180)) for t in range(60, 121, 2)]
    c.region([(0.5, top), *arch, (-0.5, top)], color="accent")
    c.path([(0.5, top), *arch, (-0.5, top)], color="muted", width=0.6)
    c.segment((-1.1, 0), (1.1, 0), color="muted", width=0.5)
    c.arc((0, 0), 1, 0, 180, color="muted", width=0.5, dash="dotted")
    for x, s in ((-1, "-1"), (0, "0"), (1, "1")):
        c.tick((x, 0), (1, 0))
        c.label((x, 0), s, pos="below", size="footnotesize")
    for f, name, pos in zip(FORMS, "bcd", ("right", "above", "above")):
        c.point(TAU[f], color="accent", r=2.2)
        c.text(TAU[f], name, pos=pos, size="footnotesize", gap=4)
    c.caption = r"roots $\tau$"
    for c, f in zip(cs[1:], FORMS):
        a, b, _ = f
        t = TAU[f]
        c.region([(0, 0), (1, 0), (1 + t[0], t[1]), t], color="accent")
        for x, n in lattice(f):
            p = (x / (2 * a), n * H / (2 * a))
            if abs(p[0]) <= XM and abs(p[1]) <= YM:
                c.point(p, color="ink", r=1.4)
        c.point((0, 0), color="accent", r=1.9)
        c.point((1, 0), color="accent", r=1.9)
        c.point(t, color="accent", r=1.9)
        c.caption = "$[%d, %d, %d]$" % f
