"""G12, Chapter 10, fig:ccls-compact-form.

The roots of sl(3, C) in three pairs. The map sigma exchanges the root spaces of a pair. On the right is the basis of
su(3) that it gives.

The program checks on matrices that sigma(x) = -x^* exchanges E_jk and -E_kj, that the eight matrices are in su(3) and
independent over R, and that the roots of the picture are the weights of the E_jk.
"""

import numpy as np

from _mtor import flat
from mhb.figlib import FULL, figure


def unit(j, k):
    e = np.zeros((3, 3), complex)
    e[j, k] = 1
    return e


def sigma(x):
    return -x.conj().T


PAIRS = [((0, 1), r"\alpha_1", "accent", "solid"), ((1, 2), r"\alpha_2", "ink", "solid"),
         ((0, 2), r"\alpha_1 + \alpha_2", "ink", "dashed")]
E = np.eye(3)
BASIS = [1j * np.diag([1, -1, 0]), 1j * np.diag([0, 1, -1])]
H = np.diag([0.7, 0.1, -0.8])
for (j, k), *_ in PAIRS:
    x = unit(j, k)
    assert np.allclose(sigma(x), -unit(k, j))
    assert np.allclose(H @ x - x @ H, ((E[j] - E[k]) @ np.diag(H)) * x)
    BASIS += [x + sigma(x), 1j * (x - sigma(x))]
assert all(np.allclose(sigma(b), b) and abs(np.trace(b)) < 1e-12 for b in BASIS)
M = np.array([np.concatenate([b.real.ravel(), b.imag.ravel()]) for b in BASIS])
assert np.linalg.matrix_rank(M) == 8
ALT = ("Left six points at the corners of a hexagon, joined in opposite pairs by arrows with two heads. On the right four "
       "lines with two matrices each, one line for each pair and one for the diagonal matrices.")


@figure("g12-ccls-compact-form", size=(0.95 * FULL, 2.3), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def picture(a, b):
    for (j, k), name, color, dash in PAIRS:
        r = flat(E[j] - E[k])
        a.path([-0.92 * r, 0.92 * r], color=color, dash=dash, width=1.0, arrow="<->")
        for s in (1, -1):
            a.point(s * r, color=color, r=2.2)
        side = {r"\alpha_1": ("right", "left"), r"\alpha_2": ("above left", "below right"),
                r"\alpha_1 + \alpha_2": ("above right", "below left")}[name]
        a.label(r, name, pos=side[0], gap=4, color=color, size="footnotesize")
        a.label(-r, "-" + (f"({name})" if "+" in name else name), pos=side[1], gap=4, color=color, size="footnotesize")
    a.label((0.62 * flat(E[0] - E[1])), r"\sigma", pos="below", gap=3, color="accent")
    rows = [(rf"E_{{{j + 1}{k + 1}}} - E_{{{k + 1}{j + 1}}}", rf"i(E_{{{j + 1}{k + 1}}} + E_{{{k + 1}{j + 1}}})", color, dash)
            for (j, k), _, color, dash in PAIRS] + [("ih_1", "ih_2", "muted", "")]
    for n, (p, q, color, dash) in enumerate(rows):
        y = -0.62 * n
        if dash:
            b.path([(0, y), (0.5, y)], color=color, dash=dash, width=1.0)
        else:
            b.label((0.25, y), r"\mathfrak{t}", pos="center")
        b.label((1.25, y), p, pos="center", size="footnotesize")
        b.label((2.6, y), q, pos="center", size="footnotesize")
    a.caption, b.caption = "pairs of roots", r"a basis of $\mathfrak{su}(3)$"
