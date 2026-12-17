"""A5, Chapter 2, fig:splf-s3-triangle. The six automorphisms of Q(cbrt 2, omega) on the triangle of roots.

rho: theta -> omega theta, omega -> omega; kappa: complex conjugation. Each automorphism sigma = rho^a kappa^b acts on
the roots theta omega^j by theta omega^j -> rho^a(theta) * sigma(omega)^j. The program computes the six permutations
from these rules, checks that they are distinct (so they form all of S_3), and draws an arrow from each moved root to
its image (an arc outside the triangle for a 3-cycle); a fixed root gets a ring.
"""

import cmath
import math

from mhb.figlib import figure

T = 2 ** (1 / 3)
W = cmath.exp(2j * math.pi / 3)
ROOTS = [T * W ** j for j in range(3)]
R = 1.22 * T
NAMES = [r"\theta", r"\omega\theta", r"\omega^2\theta"]


def perm(a, b):
    """The permutation of root indices for rho^a kappa^b: theta -> theta omega^a, omega -> omega^(+-1)."""
    s = -1 if b else 1
    return tuple((a + s * j) % 3 for j in range(3))


PERMS = [perm(a, b) for b in (0, 1) for a in (0, 1, 2)]
assert len(set(PERMS)) == 6
for (a, b), p in zip([(a, b) for b in (0, 1) for a in (0, 1, 2)], PERMS):
    th = T * W ** a
    om = W if b == 0 else W.conjugate()
    for j in range(3):
        assert abs(th * om ** j - ROOTS[p[j]]) < 1e-12
assert PERMS[3] == (0, 2, 1)  # kappa fixes theta and swaps the other two
TITLES = [r"\mathrm{id}", r"\rho", r"\rho^2", r"\kappa", r"\rho\kappa", r"\rho^2\kappa"]

ALT = ("Six small triangles of roots in two rows of three. In each, theta is on the right, omega theta upper left, "
       "omega squared theta lower left. Top row: the identity with every root ringed, rho with arrows theta to omega "
       "theta to omega squared theta to theta, and rho squared with the arrows the other way. Bottom row: kappa fixes "
       "theta and swaps the other two; rho kappa fixes omega squared theta and swaps theta and omega theta; rho "
       "squared kappa fixes omega theta and swaps theta and omega squared theta.")


@figure("a5-splf-s3-triangle", size=(5.3, 3.4), panels=6, cols=3, alt=ALT)
def six(*cs):
    pts = [(z.real, z.imag) for z in ROOTS]
    for c, p, title in zip(cs, PERMS, TITLES):
        c.polygon(pts, color="muted", width=0.5, fill=None)
        for q, nm, pos in zip(pts, NAMES, ("right", "above", "below")):
            c.point(q, nm, pos=pos, color="ink", r=2.0, size="footnotesize")
        for j in range(3):
            if p[j] == j:
                c.circle(pts[j], 0.17, color="accent", width=0.7)
                continue
            a, b = pts[j], pts[p[j]]
            if p[p[j]] == j:  # a swap: one two-headed arrow, drawn once
                if j < p[j]:
                    c.path([a, b], color="accent", width=0.9, arrow="<->")
                continue
            # a 3-cycle: an arc outside the triangle, counterclockwise for rho and clockwise for rho^2
            a0, a1 = 120 * j, 120 * p[j]
            if (p[j] - j) % 3 == 1:
                c.arc((0, 0), R, a0 + 20, a1 - 20 if a1 > a0 else a1 + 340, color="accent", width=0.9, arrow="->")
            else:
                c.arc((0, 0), R, a1 + 20, a0 - 20 if a0 > a1 else a0 + 340, color="accent", width=0.9, arrow="<-")
        c.label((-0.12, 0), title, pos="center", color="accent")
        c.view(-1.7, 1.9, -1.7, 1.7)
