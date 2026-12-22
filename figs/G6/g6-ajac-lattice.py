"""G6, Chapter 7, fig:ajac-lattice. A period lattice in C, and the two projections of a product lattice in C^2.

(a) The lattice Z + tau Z with tau = 0.35 + 0.95i, its parallelogram and the periods 1 and tau.
(b) The lattices Z + tau_1 Z and Z + tau_2 Z with tau_1 = i and tau_2 = -0.4 + 1.1i, at one scale. A point of the
lattice in C^2 is a pair, and the panel marks one pair, (1 + tau_1, 2 + tau_2). The program checks that this pair is
n + Zm with n = (1, 2) and m = (1, 1), and that the eight real coordinates of the four periods are independent.
"""

import numpy as np

from mhb.figlib import FULL, figure

TAU, T1, T2 = complex(0.35, 0.95), complex(0, 1), complex(-0.4, 1.1)
Z = np.array([[T1, 0], [0, T2]])
PAIR = np.array([1, 2]) + Z @ np.array([1, 1])
assert np.allclose(PAIR, [1 + T1, 2 + T2])
G = np.hstack([np.eye(2), Z])
assert abs(np.linalg.det(np.vstack([G.real, G.imag]))) > 0.5

ALT = ("Two panels. (a) Dots of a slanted lattice with one shaded parallelogram; arrows go from 0 to 1 and to tau. "
       "(b) Two smaller lattices side by side with a times sign between them, one with the arrows 1 and tau 1 and "
       "square cells, the other with the arrows 1 and tau 2 and slanted cells. One dot of each has a ring.")


def lattice(c, tau, ox, name, box, ring=None):
    x0, x1, y0, y1 = box

    def at(z):
        return (ox + z.real, z.imag)

    c.region([at(z) for z in (0, 1, 1 + tau, tau)], color="accent", k=0.84, edge="muted", width=0.5)
    for n in range(-4, 5):
        for m in range(-6, 7):
            z = m + n * tau
            if x0 - 1e-9 <= z.real <= x1 + 1e-9 and y0 <= z.imag <= y1:
                c.point(at(z), r=1.4)
    c.arrow(at(0), at(0.96 + 0j), color="accent", width=1.1)
    c.arrow(at(0), at(0.96 * tau), color="accent", width=1.1)
    c.label(at(0), "0", pos="below", size="footnotesize", gap=4)
    c.label(at(1), "1", pos="below", size="footnotesize", gap=4)
    c.label(at(tau), name, pos="above left", size="footnotesize", gap=3)
    if ring is not None:
        c.point(at(ring), r=3.6, hollow=True, color="ink")
        c.point(at(ring), r=1.4)


@figure("g6-ajac-lattice", size=(FULL * 0.95, 2.0), panels=2, ratios=(1.0, 1.6), share=False, alt=ALT)
def plot(a, b):
    lattice(a, TAU, 0, r"\tau", (-1.1, 1.8, -1, 2))
    lattice(b, T1, 0, r"\tau_1", (-1, 2, -1.2, 2.3), PAIR[0])
    b.label((2.55, 0.5), r"\times", pos="center")
    lattice(b, T2, 4.3, r"\tau_2", (-1.25, 1.9, -1.2, 2.3), PAIR[1])
