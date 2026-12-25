"""T2, Chapter 9, fig:cyfd-units. The unit u = 1 + zeta - zeta^3 of Z[zeta_5] and its image under sigma_2.

The program checks that the norm of u is 1, that u/ubar is zeta and that sigma_2(u)/sigma_2(ubar) is zeta^2, and that the
absolute values are the square of the golden ratio and its inverse.
"""

import cmath
import math

from mhb.figlib import FULL, figure, tint

Z = cmath.exp(2j * math.pi / 5)
CONJ = [1 + Z ** a - Z ** (3 * a) for a in range(1, 5)]
assert abs(math.prod(CONJ) - 1) < 1e-9
U, V = CONJ[0], CONJ[1]
G = (1 + math.sqrt(5)) / 2
assert abs(U / U.conjugate() - Z) < 1e-9 and abs(V / V.conjugate() - Z ** 2) < 1e-9
assert abs(abs(U) - G * G) < 1e-9 and abs(abs(V) - 1 / G ** 2) < 1e-9

ALT = ("Two panels with the unit circle. Left, u and its conjugate, far outside the circle on two rays from 0, and the "
       "quotient zeta on the circle. Right, sigma_2(u) and its conjugate, inside the circle, and the quotient zeta^2 on "
       "the circle.")


def xy(w):
    return (w.real, w.imag)


def panel(c, w, m, names, power):
    c.segment((m[0], 0), (m[1], 0), color="muted", width=0.5)
    c.segment((0, m[2]), (0, m[3]), color="muted", width=0.5)
    c.circle((0, 0), 1, color=tint("ink", 0.5), width=0.7)
    for v, name, s in ((w, names[0], 1), (w.conjugate(), names[1], -1)):
        c.segment((0, 0), xy(v), color="ink", width=0.8)
        up = v.imag > 0
        c.point(xy(v), name, pos=("above" if up else "below") if abs(w) > 1 else ("above left" if up else "below left") if v.real < 0 else ("above right" if up else "below right"),
                r=2.2, size="footnotesize")
    q = w / w.conjugate()
    c.segment((0, 0), xy(q), color="accent", width=0.8, dash="dashed")
    c.point(xy(q), power, pos="above right" if q.real > 0 else "above left", color="accent", r=2.4, size="footnotesize")


@figure("t2-cyfd-units", size=(FULL, 2.6), panels=2, alt=ALT)
def plot(c, d):
    lo, hi = min(-1.15, U.real), max(1.15, U.real)
    panel(c, U, (lo - 0.2, hi + 0.2, -1.75, 1.75), ("u", r"\bar u"), r"u/\bar u = \zeta")
    panel(d, V, (-1.2, 1.2, -1.2, 1.2), (r"\sigma_2(u)", r"\sigma_2(\bar u)"), r"\sigma_2(u/\bar u) = \zeta^2")
