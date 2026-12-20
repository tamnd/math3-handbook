"""A6, Chapter 10, fig:ssm-complement. The proof of the complement lemma in k^2 = S_1 + S_2 + S_3.

N is the line y = 2x, S_1 the first axis, S_2 the second axis and S_3 the line y = -x. The program checks that N
meets S_1 in 0, that N and S_1 span the plane, and that S_2 and S_3 then lie in N + S_1.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

DIR = {"N": (1, 2), "S_1": (1, 0), "S_2": (0, 1), "S_3": (1, -1)}


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def coords(v, u, w):
    """The a, b with v = a u + b w, by Cramer's rule."""
    d = Fraction(det(u, w))
    return det(v, w) / d, det(u, v) / d


assert det(DIR["N"], DIR["S_1"]) == -2  # N meets S_1 in 0, and they span the plane
for name in ("S_2", "S_3"):
    a, b = coords(DIR[name], DIR["N"], DIR["S_1"])
    v = DIR[name]
    assert (a * DIR["N"][0] + b * DIR["S_1"][0], a * DIR["N"][1] + b * DIR["S_1"][1]) == v  # lies in N + S_1

ALT = ("Three copies of a plane with lines through the origin. Left: a line N in ink and three lines S 1, S 2 and S 3 "
       "in grey. Middle: N and S 1, which meet only at 0, with S 1 in the accent colour and the plane shaded, since "
       "N plus S 1 is the whole plane. S 2 and S 3 stay in the middle panel as unlabelled grey lines. Right: the same, with S 2 and S 3 dashed inside the shaded plane.")

R = 1.0


def line(c, x0, d, **kw):
    import math
    n = math.hypot(*d)
    u = (R * d[0] / n, R * d[1] / n)
    c.path([(x0 - u[0], -u[1]), (x0 + u[0], u[1])], **kw)
    return (x0 + u[0], u[1])


def panel(c, x0, stage):
    if stage > 0:
        c.region([(x0 - R, -R), (x0 + R, -R), (x0 + R, R), (x0 - R, R)], color="accent", k=0.92)
    for name in ("S_2", "S_3"):
        end = line(c, x0, DIR[name], color="muted", width=0.6, dash="dashed" if stage == 2 else "solid")
        if stage != 1:
            c.label(end, name, pos="above right" if name == "S_3" else "above", size="footnotesize", color="muted")
    end = line(c, x0, DIR["S_1"], color="accent" if stage else "muted", width=1.0 if stage else 0.6)
    c.label(end, "S_1", pos="right", size="footnotesize", color="accent" if stage else "muted")
    end = line(c, x0, DIR["N"], color="ink", width=1.0)
    c.label(end, "N", pos="above", size="footnotesize")


@figure("a6-ssm-complement", size=(FULL, 1.6), alt=ALT)
def complement(c):
    for i in range(3):
        panel(c, 3.2 * i, i)
