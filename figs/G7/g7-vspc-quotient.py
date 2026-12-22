"""G7, Chapter 12, fig:vspc-quotient. The map (s, t) -> (s^2, st, t^2) from the plane to the cone xz = y^2.

With x = Z + X, z = Z - X and y = Y the cone is X^2 + Y^2 = Z^2. The point of the plane with the polar coordinates r, a has
the image with Z = r^2/2 and the angle 2a. The program checks this, and that p and -p have the same image.
"""

import math

from mhb.figlib import FULL, figure, tint


def image(s, t):
    x, y, z = s * s, s * t, t * t
    assert abs(x * z - y * y) < 1e-12
    return ((x - z) / 2, y, (x + z) / 2)


def ring(r, a):
    p = image(r * math.cos(a), r * math.sin(a))
    q = (r * r / 2 * math.cos(2 * a), r * r / 2 * math.sin(2 * a), r * r / 2)
    assert max(abs(i - j) for i, j in zip(p, q)) < 1e-9
    return p


N, R = 24, 1.6
A = math.radians(65)
P = (1.15 * math.cos(A), 1.15 * math.sin(A))
assert image(*P) == image(-P[0], -P[1])

ALT = ("On the left a disc of the plane with the coordinates s and t. Its upper half is darker, and the points p and -p lie "
       "opposite each other. An arrow pi goes to the right, to a double cone with an upright axis. The image of p and -p is "
       "one point of the upper nappe, and a line on this nappe is the image of the edge of the half disc.")


@figure("g7-vspc-quotient", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.05), view=(-62, 16), alt=ALT)
def quotient(a, b):
    half = [(R * math.cos(math.pi * i / 60), R * math.sin(math.pi * i / 60)) for i in range(61)]
    a.region(half, k=0.62)
    a.region([(x, -y) for x, y in half], k=0.9)
    a.circle((0, 0), R, color="muted", width=0.5)
    a.segment((-R, 0), (R, 0), color="accent", width=1.3)
    a.segment((-P[0], -P[1]), P, color="muted", width=0.5, dash="dashed")
    a.point((0, 0), color="ink", r=1.4)
    a.point(P, "p", pos="left", color="ink", size="footnotesize")
    a.point((-P[0], -P[1]), "-p", pos="right", color="ink", size="footnotesize")
    a.label((R, 0), "s", pos="right", size="footnotesize")
    a.label((0, R), "t", pos="above", size="footnotesize")
    a.arrow((R + 0.45, 0.5), (R + 1.15, 0.5), color="ink", width=0.7)
    a.label((R + 0.8, 0.5), r"\pi", pos="above", size="footnotesize")
    for i in range(N):
        p, q = ring(R, math.pi * i / N), ring(R, math.pi * (i + 1) / N)
        b.polygon3([(0, 0, 0), p, q], k=0.66, opacity=0.92, edge=tint("accent", 0.5), width=0.2)
        low = [tuple(-0.6 * z for z in w) for w in ((0, 0, 0), p, q)]
        b.polygon3(low, fill="muted", k=0.85, opacity=0.9, edge=tint("muted", 0.55), width=0.2)
    b.segment((0, 0, 0), ring(R, 0), color="accent", width=1.3)
    b.point((0, 0, 0), color="ink", r=1.4)
    b.point(image(*P), color="ink")
    b.label(image(*P), r"\pi(p) = \pi(-p)", pos="above left", size="footnotesize", gap=5, halo=True)
