"""S22, Chapter 1, fig:sty-frame.

The population and the sampling frame as two overlapping discs. The lens where they overlap is the part of the
population that the frame covers; the rest of the population is missed, and the rest of the frame is not in the
population at all.
"""
import math

from mhb.figlib import HALF, figure

R = 1.0
A, B = (0.0, 0.0), (1.1, 0.0)


def inside(p, c):
    return (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2 <= R * R + 1e-12


def circle_pts(c, n=240):
    return [(c[0] + R * math.cos(2 * math.pi * t / n), c[1] + R * math.sin(2 * math.pi * t / n)) for t in range(n)]


# The lens: the arc of A inside B, then the arc of B inside A, both in the order of the angle.
h = math.sqrt(R * R - (B[0] / 2) ** 2)
ang_a = math.atan2(h, B[0] / 2)
LENS = [(A[0] + R * math.cos(t), A[1] + R * math.sin(t)) for t in [-ang_a + 2 * ang_a * k / 60 for k in range(61)]]
LENS += [(B[0] + R * math.cos(t), B[1] + R * math.sin(t))
         for t in [math.pi - ang_a + 2 * ang_a * k / 60 for k in range(61)]]
assert all(inside(p, A) and inside(p, B) for p in LENS)


@figure("s22-sty-frame", size=(HALF, 1.6), alt="Two overlapping discs. The left disc is the population and the right disc is the sampling frame. Their overlap is shaded and marked covered; the rest of the left disc is marked missed, and the rest of the right disc is marked not in the population.")
def frame(c):
    c.region(LENS, k=0.75)
    c.polygon(circle_pts(A), color="ink", width=0.8)
    c.polygon(circle_pts(B), color="accent", width=0.8)
    c.text((A[0], 1.15), "population", pos="above")
    c.text((B[0], 1.15), "frame", pos="above", color="accent")
    c.text((B[0] / 2, 0), "covered", size="footnotesize")
    c.text((-0.45, 0), "missed", size="footnotesize")
    c.text((B[0] + 0.5, 0.08), "not in", size="footnotesize")
    c.text((B[0] + 0.5, -0.2), "population", size="footnotesize")
