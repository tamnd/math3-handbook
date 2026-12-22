"""A9, Chapter 1, fig:lalg-ideal-lattice. The ideals of b_2 and of gl_2, ordered by inclusion.

Left, b_2 with the basis a = E_11, n = E_12, d = E_22 and z = a + d: the ideals are 0, kz, kn, the planes that
contain n (one for each line of b_2 / kn, drawn as a row of dots with kn + kz among them) and b_2. Right, gl_2: 0,
kI, sl_2 and gl_2. The program checks over Q that each ideal drawn is closed under brackets with the whole algebra,
and that a plane of b_2 without n, such as span(a, d), is not an ideal.
"""

import itertools
from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure

Q = Fr


def unit(i, j):
    m = [[Q(0)] * 2 for _ in range(2)]
    m[i][j] = Q(1)
    return np.array(m, dtype=object)


def br(a, b):
    return a.dot(b) - b.dot(a)


def in_span(v, basis):
    if not basis:
        return not any(v.ravel())
    A = np.array([b.ravel() for b in basis], dtype=float).T
    sol, *_ = np.linalg.lstsq(A, np.array(v.ravel(), dtype=float), rcond=None)
    return np.allclose(A @ sol, np.array(v.ravel(), dtype=float))


def is_ideal(I, L):
    return all(in_span(br(x, u), I) for x in L for u in I)


A, N, D = unit(0, 0), unit(0, 1), unit(1, 1)
Z = A + D
B2 = [A, N, D]
PLANES = [[N, Z], [N, A], [N, D], [N, A + 2 * D], [N, A - D]]
for I in [[], [Z], [N], *PLANES, B2]:
    assert is_ideal(I, B2)
assert not is_ideal([A, D], B2)
GL2 = [unit(i, j) for i, j in itertools.product(range(2), repeat=2)]
SL2 = [unit(0, 1), unit(1, 0), A - D]
for I in [[], [Z], SL2, GL2]:
    assert is_ideal(I, GL2)
assert not is_ideal([unit(0, 1)], GL2)

ALT = ("Two diagrams of ideals ordered by inclusion, with lines from each ideal to the larger ones above it. Left, "
       "b_2: 0 at the bottom, kz and kn above it, then a row of planes that contain n, among them kn + kz, with dots "
       "for the rest of the family, and b_2 at the top. Right, gl_2: 0 at the bottom, kI and sl_2 side by side "
       "above it, and gl_2 at the top.")


def node(c, p, text):
    c.label(p, text, pos="center", halo=True)


@figure("a9-lalg-ideal-lattice", size=(FULL, 2.4), panels=2, alt=ALT)
def lattice(left, right):
    bot, kz, kn, top = (1.6, 0), (0.6, 1), (2.2, 1), (1.6, 3)
    planes = [(0.4, 2), (1.2, 2), (2.0, 2), (2.8, 2)]
    for p, q in ((bot, kz), (bot, kn), (kz, planes[0])):
        left.segment(p, q, color="muted", width=0.6)
    for p in planes:
        left.segment(kn, p, color="muted", width=0.6)
        left.segment(p, top, color="muted", width=0.6)
    node(left, bot, "0")
    node(left, kz, "kz")
    node(left, kn, "kn")
    node(left, planes[0], "kn + kz")
    for p in planes[1:]:
        left.point(p, color="accent")
    left.label((3.25, 2), r"\cdots", pos="center")
    node(left, top, r"\mathfrak{b}_2")
    b, ki, sl, g = (1.0, 0), (0.3, 1.5), (1.7, 1.5), (1.0, 3)
    for p, q in ((b, ki), (b, sl), (ki, g), (sl, g)):
        right.segment(p, q, color="muted", width=0.6)
    node(right, b, "0")
    node(right, ki, "kI")
    node(right, sl, r"\mathfrak{sl}_2")
    node(right, g, r"\mathfrak{gl}_2")
