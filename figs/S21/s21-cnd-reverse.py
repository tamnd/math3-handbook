"""S21, Chapter 8, fig:cnd-reverse (05-cnd-reverse.md).

A small event A, mostly inside a large event B. The overlap is most of A but a small part of B, so P(B | A) is
large and P(A | B) is small. The areas are computed: P(B | A) is about 0.8 and P(A | B) about 0.13.
"""
import math

from mhb.figlib import FULL, figure

RB, RA, D = 2.0, 0.8, 1.55  # radii of B and A, distance of the centres


def lens_area(r1, r2, d):
    a1 = r1 * r1 * math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1))
    a2 = r2 * r2 * math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2))
    k = 0.5 * math.sqrt((-d + r1 + r2) * (d + r1 - r2) * (d - r1 + r2) * (d + r1 + r2))
    return a1 + a2 - k


L = lens_area(RB, RA, D)
pBA, pAB = L / (math.pi * RA ** 2), L / (math.pi * RB ** 2)
assert 0.75 < pBA < 0.85 and 0.1 < pAB < 0.15


def disc(c0, r, n=120):
    return [(c0[0] + r * math.cos(2 * math.pi * t / n), c0[1] + r * math.sin(2 * math.pi * t / n)) for t in range(n)]


@figure("s21-cnd-reverse", size=(FULL * 0.5, 1.9), alt="A large circle B and a small circle A on its right edge. Most of the small circle lies inside the large circle, and the overlap is shaded. The overlap is a large part of A but a small part of B.")
def reverse(c):
    cB, cA = (0.0, 0.0), (D, 0.0)
    c.region(disc(cB, RB), color="accent", k=0.88)
    c.region(disc(cA, RA), color="accent", k=0.88)
    pts = [p for p in disc(cA, RA, 240) if math.dist(p, cB) <= RB]
    pts += [p for p in disc(cB, RB, 480) if math.dist(p, cA) <= RA]
    c.region(sorted(pts, key=lambda p: math.atan2(p[1], p[0] - 1.6)), color="accent", k=0.45)
    c.circle(cB, RB, color="ink")
    c.circle(cA, RA, color="ink")
    c.label((-0.9, 0.0), "B", pos="center")
    c.label((D + RA, 0.0), "A", pos="right")
    c.text((0.0, -RB - 0.1), r"$P(A \mid B)$ small", pos="below", size="footnotesize", math=False)
    c.text((D + RA + 0.2, -0.7), r"$P(B \mid A)$ large", pos="right", size="footnotesize", math=False)
