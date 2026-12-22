"""A10, Chapter 4, fig:drvf-flasque. How a lift on V is extended over W with a flasque kernel.

Three pictures of the open sets V and W, drawn as disks: the difference on the common part, its extension to W, and
the glued lift. The program checks with numbers that g and g' + e agree where e = g - g'.
"""

from math import acos, cos, pi, sin, sqrt

from mhb.figlib import FULL, figure

for g, h in ((3, 1), (0, -4), (7, 7)):
    assert h + (g - h) == g                        # g' + e = g on the common part

ALT = ("Three pictures of two overlapping disks V and W. Left: g is written in V, g prime in W, and the common part "
       "is shaded. Middle: the whole disk W is shaded and has the name e. Right: both disks are shaded, with g in V "
       "and g prime plus e in W.")

R, D = 0.8, 0.95                                     # the radius, and the distance of the centers
A = acos(D / 2 / R)
assert D < 2 * R and abs(R * sin(A) - sqrt(R * R - D * D / 4)) < 1e-12


def arc(x, a, b, n=40):
    return [(x + R * cos(a + (b - a) * k / n), R * sin(a + (b - a) * k / n)) for k in range(n + 1)]


@figure("a10-drvf-flasque", size=(FULL, 1.75), alt=ALT)
def flasque(c):
    for k, x in enumerate((0.0, 3.1, 6.2)):
        w = x + D
        lens = arc(x, -A, A) + arc(w, pi - A, pi + A)
        disk = arc(w, 0, 2 * pi)
        union = arc(x, A, 2 * pi - A) + arc(w, A - pi, pi - A)
        c.region((lens, disk, union)[k], color="accent")
        c.circle((x, 0), R, color="ink", width=0.7)
        c.circle((w, 0), R, color="ink", width=0.7)
        c.label((x - 0.35, R + 0.2), "V", pos="center", color="muted", size="footnotesize")
        c.label((w + 0.35, R + 0.2), "W", pos="center", color="muted", size="footnotesize")
        if k == 0:
            c.label((x + D / 2, 0), "g-g'", pos="center", size="footnotesize", color="accent")
        if k != 1:
            c.label((x - 0.3, 0), "g", pos="center")
            c.label((w + 0.3, 0), "g'" if k == 0 else "g'+e", pos="center", size="" if k == 0 else "footnotesize")
        else:
            c.label((w, 0), "e", pos="center", color="accent")
