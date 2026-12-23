"""G12, Chapter 7, fig:pewe-blocks.

L^2(G) as a row of square blocks with the side d_V. Top: U(1), blocks of side 1 for the characters z^m. Bottom: SU(2),
blocks of the sides 1, 2, 3, 4, 5 for V_0, ..., V_4.

The program checks by exact integration over SU(2) that the block of V_1 is orthogonal: the monomials a, b and their
conjugates have the mean square 1/2 and no mixed means.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

n = 48
eta = (np.arange(n) + 0.5) / n * math.pi / 2
ang = np.arange(8) / 8 * 2 * math.pi
A, B, C = np.meshgrid(eta, ang, ang, indexing="ij")
W = np.sin(2 * A)
W /= W.sum()
a, b = np.cos(A) * np.exp(1j * B), np.sin(A) * np.exp(1j * C)
F = [a, -b.conj(), b, a.conj()]
GRAM = np.array([[(W * f.conj() * g).sum() for g in F] for f in F])
assert np.allclose(GRAM, np.eye(4) / 2, atol=1e-10)
ALT = ("Top: a row of equal small squares with the labels 1, z, z to the power -1, and so on. Bottom: square blocks of 1, "
       "4, 9, 16 and 25 small squares in a row.")
Q = 0.36


def block(c, x, y, d, first=False):
    for i in range(d):
        for j in range(d):
            p, q = x + i * Q, y + j * Q
            c.path([(p, q), (p + Q, q), (p + Q, q + Q), (p, q + Q)], closed=True, color="muted", width=0.5)
    c.region([(x, y), (x + d * Q, y), (x + d * Q, y + d * Q), (x, y + d * Q)], k=0.88)
    c.path([(x, y), (x + d * Q, y), (x + d * Q, y + d * Q), (x, y + d * Q)], closed=True, color="accent", width=1.1)


@figure("g12-pewe-blocks", size=(0.95 * FULL, 2.5), alt=ALT)
def picture(c):
    x, y = 0.0, 5 * Q + 1.15
    for s in ("1", "z", "z^{-1}", "z^2", "z^{-2}", "z^3", "z^{-3}"):
        block(c, x, y, 1)
        c.label((x + Q / 2, y), s, pos="below", gap=3.2, size="footnotesize")
        x += Q + 0.62
    c.label((x, y + Q / 2), r"\cdots", pos="center")
    c.label((-0.35, y + Q / 2), "U(1)", pos="left", gap=2)
    x = 0.0
    for m in range(5):
        block(c, x, 0, m + 1)
        c.label((x + (m + 1) * Q / 2, 0), f"V_{m}", pos="below", gap=3.2, size="footnotesize")
        x += (m + 1) * Q + 0.4
    c.label((x + 0.1, Q / 2), r"\cdots", pos="center")
    c.label((-0.35, Q / 2), "SU(2)", pos="left", gap=2)
