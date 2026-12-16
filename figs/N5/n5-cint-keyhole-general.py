"""N5, Chapter 3, fig:cint-keyhole-general.

(a) The cycle Gamma = C(0, 2) - C(0, 0.8) in the region 0.4 < |z| < 2.6: its index is 1 on the ring between the
circles and 0 elsewhere off the trace, so it is 0 at each point off the region. (b) A keyhole curve that follows the
two circles and joins them by two segments along the positive real axis, a gap of 0.12 apart. Its integral of a
holomorphic function on the region is the integral along Gamma, up to the two segments, whose integrals cancel as
the gap shrinks.

The method: the program builds the keyhole polygon, checks that its index is 1 at points of the ring away from the
gap and 0 at 0 and at 2.4i, and checks that the integral of 1/z + z along it tends to the integral along Gamma, which
is 0, as the gap shrinks.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R1, R2, GAP = 0.8, 2.0, 0.12


def keyhole(gap, m=1500):
    a2, a1 = math.asin(gap / 2 / R2), math.asin(gap / 2 / R1)
    out = [R2 * cmath.exp(1j * (a2 + (2 * math.pi - 2 * a2) * k / m)) for k in range(m + 1)]
    inn = [R1 * cmath.exp(1j * (2 * math.pi - a1 - (2 * math.pi - 2 * a1) * k / m)) for k in range(m + 1)]
    return out + inn


def index(poly, a):
    n = len(poly)
    return sum(cmath.phase((poly[(k + 1) % n] - a) / (poly[k] - a)) for k in range(n)) / (2 * math.pi)


K = keyhole(GAP)
for a, want in ((1.4j, 1), (-1.4, 1), (-1.4j, 1), (0, 0), (2.4j, 0), (3, 0)):
    assert abs(index(K, a) - want) < 1e-9


def runs(gap, f, n=4000):
    """The integrals of f along the two straight runs of the keyhole, by the midpoint rule with n pieces each."""
    a2, a1 = math.asin(gap / 2 / R2), math.asin(gap / 2 / R1)
    total = 0
    ends = ((R2 * cmath.exp(-1j * a2), R1 * cmath.exp(-1j * a1)), (R1 * cmath.exp(1j * a1), R2 * cmath.exp(1j * a2)))
    for p, q in ends:
        total += sum(f(p + (q - p) * (k + 0.5) / n) for k in range(n)) * (q - p) / n
    return total


RUNS = [abs(runs(g, lambda z: 1 / z + z)) for g in (0.12, 0.012, 0.0012)]
assert RUNS[0] > RUNS[1] > RUNS[2] and RUNS[2] < 1e-3
ALT = ("Two panels. Left: a region between dashed circles of radii 0.4 and 2.6, and inside it two circles of radii "
       "0.8 and 2, the outer one with a counterclockwise arrow and the inner one clockwise; the ring between them is "
       "shaded and marked n = 1. Right: a keyhole curve that runs counterclockwise around the outer circle, in along "
       "the positive real axis, clockwise around the inner circle, and back out along the axis, with a narrow gap "
       "between the two straight runs.")


def ring(r1, r2, m=200):
    outer = [(r2 * math.cos(2 * math.pi * k / m), r2 * math.sin(2 * math.pi * k / m)) for k in range(m + 1)]
    inner = [(r1 * math.cos(-2 * math.pi * k / m), r1 * math.sin(-2 * math.pi * k / m)) for k in range(m + 1)]
    return outer + inner


@figure("n5-cint-keyhole-general", size=(FULL, 2.3), panels=2, aspect="equal", alt=ALT)
def keyhole_fig(a, b):
    for cv in (a, b):
        cv.view(-2.75, 2.75, -2.75, 2.75)
        cv.circle((0, 0), 2.6, color="muted", width=0.5, dash="dashed")
        cv.circle((0, 0), 0.4, color="muted", width=0.5, dash="dashed")
    a.region(ring(R1, R2), color="accent", k=0.8)
    a.circle((0, 0), R2, color="accent", width=1.2)
    a.circle((0, 0), R1, color="accent", width=1.2)
    a.arrow((R2 * math.cos(0.9), R2 * math.sin(0.9)), (R2 * math.cos(1.05), R2 * math.sin(1.05)), color="accent")
    a.arrow((R1 * math.cos(1.2), R1 * math.sin(1.2)), (R1 * math.cos(0.95), R1 * math.sin(0.95)), color="accent")
    a.label((0, 1.4), "n = 1", pos="center", size="footnotesize")
    a.label((0, 0), "0", pos="center", size="footnotesize")
    a.caption = r"$\Gamma = C(0, 2) - C(0, 0.8)$"
    pts = [(z.real, z.imag) for z in K]
    b.region(pts, color="accent", k=0.8)
    b.curve(pts + [pts[0]])
    b.arrow((R2 * math.cos(0.9), R2 * math.sin(0.9)), (R2 * math.cos(1.05), R2 * math.sin(1.05)), color="accent")
    b.arrow((R1 * math.cos(1.2), R1 * math.sin(1.2)), (R1 * math.cos(0.95), R1 * math.sin(0.95)), color="accent")
    b.arrow((1.2, GAP / 2), (1.5, GAP / 2), color="accent")
    b.arrow((1.5, -GAP / 2), (1.2, -GAP / 2), color="accent")
    b.caption = "the keyhole curve"
