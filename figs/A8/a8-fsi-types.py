"""A8, Chapter 10, fig:fsi-types. The three types of an irreducible representation, with one example each.

The program computes the indicator nu = (1/|G|) sum tr rho(g^2) of the three examples from their matrices: psi of
D_4 from the quarter turn and a mirror, chi_1 of C_3 from omega, and psi of Q_8 from sigma(i), sigma(j). It checks
1, 0, -1. It also checks the invariant forms: the identity matrix is kept by D_4 and is symmetric, the matrix of
delta(u, v) = u1 v2 - u2 v1 is kept by Q_8 and is alternating, and chi_1 is not real valued, so C_3 keeps no form on
that line (a form B with B(gu, gu) = omega^2 B(u, u) is zero).
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure, tint

I2 = np.eye(2, dtype=complex)


def key(m):
    return tuple(np.round(np.asarray(m, dtype=complex).ravel(), 9))


def generate(gens, e):
    out = {key(e): e}
    while True:
        new = dict(out)
        for a in out.values():
            for b in gens:
                new[key(a @ b)] = a @ b
        if len(new) == len(out):
            return list(out.values())
        out = new


def nu(G):
    return sum(np.trace(g @ g) for g in G) / len(G)


W = cmath.exp(2j * math.pi / 3)
D4 = generate([np.array([[0, -1], [1, 0]], dtype=complex), np.array([[1, 0], [0, -1]], dtype=complex)], I2)
Q8 = generate([np.array([[1j, 0], [0, -1j]]), np.array([[0, 1], [-1, 0]], dtype=complex)], I2)
C3 = generate([np.array([[W]])], np.eye(1, dtype=complex))
assert (len(D4), len(C3), len(Q8)) == (8, 3, 8)
NU = [nu(D4), nu(C3), nu(Q8)]
assert np.allclose(NU, [1, 0, -1])
M_SYM, M_ALT = np.eye(2), np.array([[0, 1], [-1, 0]])
assert all(np.allclose(g.T @ M_SYM @ g, M_SYM) for g in D4)
assert all(np.allclose(g.T @ M_ALT @ g, M_ALT) for g in Q8)
assert abs(W * W - 1) > 0.5 and abs(W.imag) > 0.5

ALT = ("Three boxes. Real: nu = 1, a symmetric invariant form, B of u, v = B of v, u; example psi of D 4. Complex: "
       "nu = 0, no invariant form; example chi 1 of C 3. Quaternionic: nu = minus 1, an alternating invariant form, "
       "B of u, v = minus B of v, u, and an action of the quaternions H; example psi of Q 8.")

BOXES = [
    ("real", "series1", ["\\nu = 1", "B(u, v) = B(v, u)"], None, "\\psi \\text{ of } D_4"),
    ("complex", "series2", ["\\nu = 0"], "no invariant form", "\\chi_1 \\text{ of } C_3"),
    ("quaternionic", "series3", ["\\nu = -1", "B(u, v) = -B(v, u)"], "an action of $\\mathbb{H}$",
     "\\psi \\text{ of } Q_8"),
]


@figure("a8-fsi-types", size=(FULL, 1.75), alt=ALT)
def types(c):
    w, gap, h = 4.1, 0.55, 3.1
    for k, (title, col, maths, words, example) in enumerate(BOXES):
        x0 = k * (w + gap)
        c.rounded_rect(x0, 0, x0 + w, h, 0.25, color=col, width=0.8, fill=tint(col, 0.9))
        xm = x0 + w / 2
        c.text((xm, h - 0.4), title, pos="center", size="footnotesize", color=col)
        y = h - 1.0
        for m in maths:
            c.label((xm, y), m, pos="center", size="footnotesize")
            y -= 0.55
        if words:
            c.text((xm, y), words, pos="center", size="footnotesize")
        c.label((xm, 0.4), example, pos="center", size="footnotesize")
