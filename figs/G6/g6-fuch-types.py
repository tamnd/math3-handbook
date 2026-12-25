"""G6, Chapter 10, fig:fuch-types. The points T^n(z) for an elliptic, a parabolic and a hyperbolic map of H.

(a) T is the rotation by 60 degrees round 1.2i, so T^6 = 1, and z has the hyperbolic distance 0.95 from this point. The dashed
curve is the hyperbolic circle, whose Euclidean centre is 1.2 cosh(0.95) i. (b) T(z) = z + 1 with z = -0.75 + 1.3i, for n = -1, ..., 2.
(c) T(z) = 3z/2 with z = 0.75 + 1.1i, for n = -4, ..., 2, and two more rays from 0. The program checks that the points lie on the
curves.
"""

import cmath
import math

from mhb.figlib import FULL, figure

from fuchkit import act, power

C, R = 1.2, 0.95
ROT = (math.cos(math.pi / 6), C * math.sin(math.pi / 6), -math.sin(math.pi / 6) / C, math.cos(math.pi / 6))
Z = 1j * C * math.exp(R)
A = [act(power(ROT, k), Z) for k in range(6)]
MID, RAD = C * math.cosh(R), C * math.sinh(R)
assert abs(act(ROT, 1j * C) - 1j * C) < 1e-12 and abs(act(power(ROT, 6), Z) - Z) < 1e-9
assert all(abs(abs(z - 1j * MID) - RAD) < 1e-9 for z in A) and len({round(z.real, 6) + 1j * round(z.imag, 6) for z in A}) == 6
B = [-0.75 + 1.3j + k for k in range(-1, 3)]
W = 0.75 + 1.1j
H = [1.5 ** k * W for k in range(-4, 3)]
assert all(abs(cmath.phase(z) - cmath.phase(W)) < 1e-12 for z in H)

ALT = ("Three half-planes over a real line. (a) Six points on a dashed circle round a marked point p, with a curved arrow from "
       "z to T z. (b) Four points with equal distances on a horizontal dashed line, with an arrow from z to T z to the right. "
       "(c) Three dashed rays from 0. On the right one there are seven points, whose distance grows with the height, and an arrow "
       "from z up to T z.")


def bent(p, q, h, out=False, n=24):
    """An arc from p to q that bends by h to the left, or with out to the right, shortened at both ends."""
    m = (p + q) / 2 + (-1j if out else 1j) * (q - p) * h
    f = lambda t: (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t * t * q
    return [(f(t).real, f(t).imag) for t in (0.14 + 0.72 * k / n for k in range(n + 1))]


@figure("g6-fuch-types", size=(FULL, 1.75), panels=3, share=False, alt=ALT)
def plot(a, b, c):
    for p in (a, b, c):
        p.view(-2.1, 2.1, -0.6, 3.6)
        p.segment((-2.1, 0), (2.1, 0), color="ink", width=1.0)
        p.label((-1.9, 0.3), "H", pos="center", size="footnotesize")
    a.circle((0, MID), RAD, color="muted", width=0.6, dash="dashed")
    a.point((0, C), "p", pos="right", hollow=True, size="footnotesize")
    for z in A:
        a.point((z.real, z.imag), color="series1", r=2)
    q = A[1]
    assert q.real < 0
    a.path(bent(A[0], q, 1.05, out=True), color="series1", width=0.8, arrow="->")
    a.label((0, Z.imag), "z", pos="below", size="footnotesize", gap=5)
    a.label((q.real, q.imag), "T(z)", pos=0, size="footnotesize", gap=5)
    y = B[0].imag
    b.segment((-2.1, y), (2.1, y), color="muted", width=0.6, dash="dashed")
    for z in B:
        b.point((z.real, z.imag), color="series1", r=2)
    b.path(bent(B[1], B[2], 0.45), color="series1", width=0.8, arrow="->")
    b.label((B[1].real, y), "z", pos="below", size="footnotesize", gap=4)
    b.label((B[2].real, y), "T(z)", pos="below", size="footnotesize", gap=4)
    for w in (W, 0.12 + 1j, -0.6 + 1j):
        e = 3.25 / w.imag
        c.segment((0, 0), (w.real * e, 3.25), color="muted", width=0.6, dash="dashed")
    for z in H:
        c.point((z.real, z.imag), color="series1", r=2)
    c.path(bent(H[4], H[5], 0.45), color="series1", width=0.8, arrow="->")
    c.label((H[4].real, H[4].imag), "z", pos=-25, size="footnotesize", gap=4)
    c.label((H[5].real, H[5].imag), "T(z)", pos=-25, size="footnotesize", gap=4)
    c.label((0, 0), "0", pos="below", size="footnotesize")
