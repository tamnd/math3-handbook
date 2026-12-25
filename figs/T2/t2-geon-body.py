"""T2, Chapter 5, fig:geon-body. The body |x| + 2|z| <= t in R x C, a double cone.

The picture is a parallel projection, with the x axis upward. The program finds the tangents from an apex to the ellipse
of the disc. It checks the volume pi t^3/6 by the sum of the areas of thin slices, and the symmetry.
"""

import math

from mhb.figlib import WIDE, figure

T = 2.0
R = T / 2
SLICES = 20000
VOL = sum(math.pi * ((T - abs(-T + 2 * T * (k + 0.5) / SLICES)) / 2) ** 2 for k in range(SLICES)) * 2 * T / SLICES
assert math.isclose(VOL, math.pi * T ** 3 / 6, rel_tol=1e-6)
assert math.isclose(2 * math.pi * R * R * T / 3, math.pi * T ** 3 / 6)
E = math.radians(16)
RX, RY, H = R, R * math.sin(E), T * math.cos(E)
PHI = math.asin(RY / H)                                  # the point where the tangent from (0, H) meets the ellipse
Q = (RX * math.cos(PHI), RY * math.sin(PHI))
# at Q the tangent of the ellipse x^2/RX^2 + y^2/RY^2 = 1 goes through (0, H)
assert math.isclose(H * Q[1] / RY ** 2, 1)


def ell(a0, a1):
    n = 48
    return [(RX * math.cos(a0 + (a1 - a0) * k / n), RY * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]


ALT = ("A double cone with a vertical axis. The two apexes are at the heights t and -t. The common disc in the middle has "
       "the radius t/2 and is drawn as a flat ellipse, with its back half dashed.")


@figure("t2-geon-body", size=(WIDE * 0.8, 3.1), alt=ALT)
def plot(c):
    c.region([(0, H), (-Q[0], Q[1])] + ell(math.pi, 2 * math.pi) + [Q], color="accent", k=0.85)
    c.region([(0, -H), (-Q[0], -Q[1])] + ell(math.pi, 2 * math.pi)[1:-1] + [(Q[0], -Q[1])], color="accent", k=0.72)
    for s in (1, -1):
        for u in (Q[0], -Q[0]):
            c.segment((0, s * H), (u, s * Q[1]), color="accent", width=1.0)
    c.path(ell(math.pi, 2 * math.pi), color="accent", width=1.0)
    c.path(ell(0, math.pi), color="accent", width=0.7, dash="dashed")
    c.segment((0, -H), (0, H), color="muted", width=0.5, dash="dashed")
    c.arrow((0, H), (0, H + 0.45), color="ink", width=0.6)
    c.label((0, H + 0.45), "x", pos="right", size="footnotesize")
    c.arrow((0, 0), (RX, 0), color="ink", width=0.8)
    c.label((RX, 0), r"\lvert z \rvert = t/2", pos="right", size="footnotesize", gap=5)
    c.point((0, H), color="ink", r=1.6)
    c.point((0, -H), color="ink", r=1.6)
    c.point((0, 0), color="ink", r=1.6)
    c.label((0, H), "x = t", pos="right", size="footnotesize", gap=8)
    c.label((0, -H), "x = -t", pos="right", size="footnotesize", gap=8)
