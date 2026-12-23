"""G13, Chapter 12, fig:fop-open-cover. Gluing the pieces X_i, and the morphism of an element over T."""

from math import cos, hypot, pi, sin

from mhb.figlib import FULL, figure

R = 1.25
X1, X2 = (0.0, 0.0), (1.5, 0.0)                    # the centres of two pieces that are glued
AT = 6.0                                           # the left end of T in the right picture


def disc(p, r=R, n=90):
    return [(p[0] + r * cos(2 * pi * i / n), p[1] + r * sin(2 * pi * i / n)) for i in range(n + 1)]


def lens(p, q, r=R, n=40):
    """The common part of two discs with the same radius, for centres on one horizontal line."""
    half = pi / 2 - (pi / 2 - _angle(p, q, r))
    right = [(p[0] + r * cos(-half + 2 * half * i / n), p[1] + r * sin(-half + 2 * half * i / n)) for i in range(n + 1)]
    left = [(q[0] - r * cos(-half + 2 * half * i / n), q[1] - r * sin(-half + 2 * half * i / n)) for i in range(n + 1)]
    return right + left


def _angle(p, q, r):
    from math import acos

    return acos((q[0] - p[0]) / 2 / r)


assert all(hypot(x - p[0], y - p[1]) < R + 1e-9 for x, y in lens(X1, X2) for p in (X1, X2))
ALT = ("Left, two discs X1 and X2 overlap, and the common part is shaded and has the name U12. Right, a segment T is "
       "covered by two overlapping segments T1 and T2. An arrow goes from T1 up to the disc X1, and another one from "
       "T2 up to the disc X2. The two discs overlap as before.")


@figure("g13-fop-open-cover", size=(FULL, 2.3), alt=ALT)
def open_cover(c):
    for dx in (0.0, 7.2):
        p, q = (X1[0] + dx, X1[1]), (X2[0] + dx, X2[1])
        c.region(lens(p, q), color="accent", k=0.8)
        for m, name, side in ((p, "X_1", -1), (q, "X_2", 1)):
            c.curve(disc(m), color="ink", width=1.0)
            c.label((m[0] + side * 0.55, 0.0), name, pos="center")
        c.label(((p[0] + q[0]) / 2, 0.0), "U_{12}", pos="center", color="accent", size="footnotesize")
    mid = 7.2 + 0.75
    ends = (mid - 2.6, mid + 2.6)
    c.segment((ends[0], -3.0), (ends[1], -3.0), color="ink", width=1.4)
    c.label((ends[1], -3.0), "T", pos="right", gap=5)
    for a, b, name, to, y in ((ends[0], mid + 0.6, "T_1", X1, -2.65), (mid - 0.6, ends[1], "T_2", X2, -2.4)):
        c.segment((a, y), (b, y), color="accent", width=1.6)
        x = a + 0.8 if name == "T_1" else b - 0.8
        c.arrow((x, y + 0.12), (7.2 + to[0] + (-0.55 if name == "T_1" else 0.55), -1.25))
        c.label((a if name == "T_1" else b, y), name, pos="left" if name == "T_1" else "right", gap=5, color="accent")
