"""P4, Chapter 3, fig:drift-harmonic. The probability to hit 20 before 0, as a harmonic function on 1, ..., 19.

The walk on {0, ..., 20} steps up with the probability p and down with 1 - p, and stops at 0 and 20. For p = 1/2 the
probability f(x) = P_x(tau_20 < tau_0) is x/20, and for p = 0.6 it is (1 - r^x)/(1 - r^20) with r = 2/3. The program
solves the linear system f(x) = p f(x + 1) + (1 - p) f(x - 1), f(0) = 0, f(20) = 1, and checks these formulas. The
dashed chord joins the values at 2 and 4 for p = 0.6; the ring on it, 0.6 of the way up, has the height f(3).
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 20


def solve(p):
    m = np.zeros((N + 1, N + 1))
    b = np.zeros(N + 1)
    m[0, 0] = m[N, N] = 1
    b[N] = 1
    for x in range(1, N):
        m[x, x], m[x, x + 1], m[x, x - 1] = 1, -p, -(1 - p)
    return np.linalg.solve(m, b)


HALF, SIX = solve(0.5), solve(0.6)
X = np.arange(N + 1)
R = 2 / 3
assert np.allclose(HALF, X / N) and np.allclose(SIX, (1 - R ** X) / (1 - R ** N))
assert abs(0.6 * SIX[4] + 0.4 * SIX[2] - SIX[3]) < 1e-12

if __name__ == "__main__":
    print(f"p = 0.6: f(3) = {SIX[3]:.4f}, f(5) = {SIX[5]:.4f}")

ALT = ("Dots at the states 0 to 20. For p = 1/2 the dots lie on the straight line x/20. For p = 0.6 they rise fast "
       "from 0 and flatten near 1; a dashed chord joins the dots at 2 and 4, with a ring at the "
       "height of the dot at 3.")


@figure("p4-drift-harmonic", size=(FULL, 2.2), aspect="auto", alt=ALT)
def harmonic(c):
    c.axes(0, N, 0, 1, xlabel="x", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.5, 1], over=0.08, origin=(0, 0))
    c.path([(2, SIX[2]), (4, SIX[4])], color="ink", width=0.5, dash="dashed")
    c.point((3.2, float(SIX[3])), color="ink", r=1.5, hollow=True)
    for f, col in ((HALF, "series1"), (SIX, "series2")):
        for x in X:
            c.point((float(x), float(f[x])), color=col, r=1.5)
    c.label((11, 0.55), r"p = \frac12", pos="below right", color="series1", size="footnotesize")
    c.label((7, SIX[7]), r"p = 0.6", pos="below right", color="series2", size="footnotesize")
