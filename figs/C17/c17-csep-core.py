"""C17, Chapter 1, fig:csep-core. A point of the core and a point of the boundary.

The convex set C is the ellipse x^2/4 + y^2 <= 1 cut by the line y <= 0.6. From the point a = (-0.4, -0.1) each ray
a + t d with a unit direction d stays in C for 0 <= t <= t(d), with t(d) > 0, so a is in the core of C. From the point
b = (1.2, 0.6) of the boundary the ray in the direction (0, 1) leaves C at once. The program computes t(d) by bisection
and checks it.
"""

import math

from mhb.figlib import WIDE, figure


def inside(p):
    x, y = p
    return x * x / 4 + y * y <= 1 + 1e-12 and y <= 0.6 + 1e-12


A = (-0.4, -0.1)
B = (1.2, 0.6)
assert inside(A) and inside(B)
assert abs(B[0] ** 2 / 4 + B[1] ** 2 - 0.72) < 1e-12 and abs(B[1] - 0.6) < 1e-15   # b on the cut, inside the ellipse
DIRS = [(math.cos(2 * math.pi * k / 10 + 0.2), math.sin(2 * math.pi * k / 10 + 0.2)) for k in range(10)]


def reach(p, d):
    lo, hi = 0.0, 5.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if inside((p[0] + m * d[0], p[1] + m * d[1])) else (lo, m)
    return lo


T = [reach(A, d) for d in DIRS]
assert min(T) > 0.4
assert 1.3 ** 2 / 4 + 0.45 ** 2 < 1
assert reach(B, (0, 1)) < 1e-9
ANG0, ANG1 = math.asin(0.6), math.pi - math.asin(0.6)        # the cut meets the ellipse at these angles
SPAN = 2 * math.pi - (ANG1 - ANG0)
ARC = [(2 * math.cos(ANG1 + SPAN * k / 160), math.sin(ANG1 + SPAN * k / 160)) for k in range(161)]
assert abs(ARC[0][1] - 0.6) < 1e-12 and abs(ARC[-1][1] - 0.6) < 1e-12

ALT = ("An ellipse with its top cut off by a horizontal line, shaded. Inside it a point a sends ten rays in all "
       "directions, and each ray has a thick first piece inside the set. On the straight top edge a point b has an "
       "arrow that points up and leaves the set at once.")


@figure("c17-csep-core", size=(WIDE, 1.9), alt=ALT)
def core(p):
    p.region(ARC, color="accent", edge="ink")
    for d, t in zip(DIRS, T):
        p.segment(A, (A[0] + t * d[0], A[1] + t * d[1]), color="muted", width=0.4, dash="dashed")
        q = min(t, 0.32)
        p.segment(A, (A[0] + q * d[0], A[1] + q * d[1]), color="accent", width=1.2)
    p.point(A, r=1.7)
    p.label(A, "a", pos=209.5, gap=26)
    p.point(B, r=1.7)
    p.arrow(B, (B[0], B[1] + 0.45), color="ink", width=0.7)
    p.label(B, "b", pos="below right", gap=3)
    p.label((1.3, -0.45), "C", pos="center")
