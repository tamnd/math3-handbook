"""A20, Chapter 5, fig:afla-twisted. The twisted loop algebra of sl_3 for sigma(x) = -J x^T J, J the antidiagonal
matrix of ones: the layer t^n g_0 for even n and t^n g_1 for odd n, where g_0 and g_1 are the parts of sl_3 with
sigma = 1 and sigma = -1. A basis vector t^n x is drawn at (n, w), where w is its eigenvalue under ad H, H = E_11 - E_33.
The program builds sigma on the nine matrix units, splits sl_3 into the two parts, and computes the eigenvalues of
ad H on each part from the basis X = E_12 - E_23, H, Y = E_21 - E_32 and E_13, E_12 + E_23, E_11 - 2 E_22 + E_33,
E_21 + E_32, E_31. Checked: dim g_0 = 3 with the weights 1, 0, -1; dim g_1 = 5 with the weights 2, 1, 0, -1, -2;
e_0 = X sits at (0, 1), e_1 = t E_31 at (1, -2), and delta = 2 alpha_0 + alpha_1 at (1, 0)."""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

N = 3


def unit(i, j):
    return tuple(tuple(Fraction(int((r, s) == (i, j))) for s in range(1, N + 1)) for r in range(1, N + 1))


def add(*ms):
    return tuple(tuple(sum(m[r][s] for m in ms) for s in range(N)) for r in range(N))


def sc(c, m):
    return tuple(tuple(c * x for x in row) for row in m)


def mul(x, y):
    return tuple(tuple(sum(x[r][k] * y[k][s] for k in range(N)) for s in range(N)) for r in range(N))


def br(x, y):
    return add(mul(x, y), sc(-1, mul(y, x)))


J = add(unit(1, 3), unit(2, 2), unit(3, 1))


def sigma(x):
    xt = tuple(tuple(x[s][r] for s in range(N)) for r in range(N))
    return sc(-1, mul(mul(J, xt), J))


E = unit
H = add(E(1, 1), sc(-1, E(3, 3)))
G0 = {"X": add(E(1, 2), sc(-1, E(2, 3))), "H": H, "Y": add(E(2, 1), sc(-1, E(3, 2)))}
G1 = {"E_{13}": E(1, 3), "E_{12} + E_{23}": add(E(1, 2), E(2, 3)), "E_{11} - 2E_{22} + E_{33}":
      add(E(1, 1), sc(-2, E(2, 2)), E(3, 3)), "E_{21} + E_{32}": add(E(2, 1), E(3, 2)), "E_{31}": E(3, 1)}
assert all(sigma(x) == x for x in G0.values()) and all(sigma(x) == sc(-1, x) for x in G1.values())
assert sigma(sigma(E(1, 2))) == E(1, 2)


def weight(x):
    """The eigenvalue w with [H, x] = w x (x is an eigenvector)."""
    y = br(H, x)
    r, s = next((r, s) for r in range(N) for s in range(N) if x[r][s] != 0)
    w = y[r][s] / x[r][s]
    assert y == sc(w, x)
    return w


W0 = sorted(weight(x) for x in G0.values())
W1 = sorted(weight(x) for x in G1.values())
assert W0 == [-1, 0, 1] and W1 == [-2, -1, 0, 1, 2]
assert weight(G0["X"]) == 1 and weight(E(3, 1)) == -2
ALPHA0, ALPHA1 = (0, 1), (1, -2)
assert (2 * ALPHA0[0] + ALPHA1[0], 2 * ALPHA0[1] + ALPHA1[1]) == (1, 0)
NS = range(-2, 4)

ALT = ("A grid of dots with the horizontal coordinate n from -2 to 3, the power of t, and the vertical coordinate w, "
       "the eigenvalue of ad H. The columns with even n have three dots at w = 1, 0, -1, the fixed part; the columns "
       "with odd n have five dots at w = 2, 1, 0, -1, -2, the part with sigma = -1. The dot e_0 at (0, 1) and the "
       "dot e_1 at (1, -2) are in the accent colour, with arrows from the origin; the dot at (1, 0), labelled delta, "
       "is hollow and larger.")


@figure("a20-afla-twisted", size=(FULL, 2.6), aspect="equal", alt=ALT)
def draw(c):
    c.view(-3.6, 4.2, -2.8, 2.7)
    for n in NS:
        ws = W0 if n % 2 == 0 else W1
        for w in ws:
            if (n, w) in (ALPHA0, ALPHA1):
                continue
            if (n, w) == (1, 0):
                c.point((n, w), r=2.8, hollow=True)
                continue
            c.point((n, w), r=1.9)
        c.label((n, -2.55), str(n), pos="center", size="scriptsize")
    c.label((-2.5, -2.55), "n =", pos="left", size="scriptsize")
    for p, name, pos in ((ALPHA0, r"e_0", "above"), (ALPHA1, r"e_1", "right")):
        c.arrow((0, 0), (0.86 * p[0], 0.86 * p[1]), color="accent")
        c.point(p, r=2.4, color="accent")
        c.label(p, name, pos=pos, size="scriptsize")
    c.label((1, 0), r"\delta", pos="above right", size="scriptsize")
    for w in (-2, -1, 0, 1, 2):
        c.label((-2.5, w), str(w), pos="left", size="scriptsize")
    c.label((-2.5, 2.45), "w", pos="left", size="scriptsize")
