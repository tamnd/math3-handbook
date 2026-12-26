"""N12, Chapter 7, fig:krel-opening. The hydrogen atom and the size of its potential against the kinetic energy.

(a) The potential V = -1/r on 0.5 <= r <= 10, the ground state energy -1/4 (dashed) and the radial density
4 pi r^2 |psi|^2 / ||psi||^2 = r^2 exp(-r) / 2 of psi = exp(-r/2), which has its maximum exp(-2) * 2 at r = 2.
(b) For the Gaussian u = exp(-r^2 / 2 s^2) with ||u|| = 1 in L^2(R^3), the kinetic energy 3 / (2 s^2) and the
potential energy -2 / (sqrt(pi) s) against s. The program checks the density, the equation -Delta psi + V psi =
-psi/4 away from 0, and both energies by radial quadrature.
"""

import numpy as np

from mhb.figlib import FULL, figure

R = np.linspace(1e-4, 60, 600001)
DR = R[1] - R[0]
DENS = R ** 2 * np.exp(-R) / 2
assert abs(np.trapezoid(DENS, R) - 1) < 1e-9
assert abs(R[np.argmax(DENS)] - 2) < 1e-3
# the radial Laplacian psi'' + 2 psi' / r of exp(-r/2) is (1/4 - 1/r) psi, so H psi = -psi/4 away from 0
r0, hh = np.linspace(0.5, 10, 50), 1e-4
p = lambda r: np.exp(-r / 2)
lap = (p(r0 + hh) - 2 * p(r0) + p(r0 - hh)) / hh ** 2 + (p(r0 + hh) - p(r0 - hh)) / (hh * r0)
assert np.max(np.abs(lap - (0.25 - 1 / r0) * p(r0))) < 1e-6


def energies(s):
    u2 = np.exp(-R ** 2 / s ** 2)
    norm = 4 * np.pi * np.trapezoid(u2 * R ** 2, R)
    du2 = (R / s ** 2) ** 2 * u2
    kin = 4 * np.pi * np.trapezoid(du2 * R ** 2, R) / norm
    pot = -4 * np.pi * np.trapezoid(u2 * R, R) / norm
    return kin, pot


for s in (0.5, 1.0, 2.0):
    k, p = energies(s)
    assert abs(k - 1.5 / s ** 2) < 1e-6 and abs(p + 2 / (np.sqrt(np.pi) * s)) < 1e-6

ALT = ("Two panels. Left: against r from 0 to 10, the curve -1/r rising from -2 towards 0, a dashed level at "
       "-1/4, and a bump of the radial density with its peak 0.27 at r = 2. Right: against the width s from 0.3 "
       "to 3, the kinetic energy 3/(2 s^2) falling steeply from the top of the frame, and the potential energy "
       "-2/(sqrt(pi) s), negative and much flatter.")


@figure("n12-krel-opening", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def opening(a, b):
    a.axes(0, 10, -2, 0.5, xlabel="r", ylabel="", xticks=[2, 4, 6, 8], yticks=[-2, -1, 0],
           origin=(0, -2))
    a.segment((0, 0), (10, 0), color="muted", width=0.4)
    a.function(lambda r: -1 / r, 0.5, 10, n=300, color="series1")
    a.segment((0, -0.25), (10, -0.25), color="series2", width=0.7, dash="dashed")
    a.function(lambda r: r * r * np.exp(-r) / 2, 0, 10, n=300, color="series3")
    a.label((0.6, -1.7), "V = -1/r", pos="right", size="scriptsize", color="series1")
    a.label((10, -0.25), "-\\tfrac14", pos="below left", size="scriptsize", color="series2")
    a.label((2, 0.27), "\\text{density}", pos="above right", size="scriptsize", color="series3")
    b.axes(0, 3, -4, 8, xlabel="s", ylabel="", xticks=[1, 2, 3], yticks=[-4, 4, 8])
    b.function(lambda s: 1.5 / s ** 2, 0.3, 3, n=300, ymax=8, color="series1")
    b.function(lambda s: -2 / (np.sqrt(np.pi) * s), 0.3, 3, n=300, color="series2")
    b.label((1.0, 1.5), "\\lVert \\nabla u \\rVert^2", pos="above right", size="scriptsize", color="series1")
    b.label((1.0, -2 / np.sqrt(np.pi)), "\\langle u, V u \\rangle", pos="below right", size="scriptsize",
            color="series2")
    a.caption = r"$V$, the level $-\tfrac14$ and the density"
    b.caption = r"the two energies of a Gaussian"
