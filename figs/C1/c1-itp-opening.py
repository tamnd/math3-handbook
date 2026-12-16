"""C1, Chapter 3, fig:itp-opening. Runge's function and its interpolants of degree 10 on two sets of points.

Runge's function f(x) = 1/(1 + 25 x^2) is interpolated at the 11 equispaced points -1, -0.8, ..., 1 (left) and at
the 11 Chebyshev points cos(j pi/10) (right), by the barycentric formula. The program checks the largest errors on a
grid of 2001 points, which the Go example of Section 3.5 prints: 1.916 and 0.1322.
"""

import numpy as np

from _itp import bary, chebyshev, equispaced, runge, weights
from mhb.figlib import FULL, figure, style

T = np.linspace(-1, 1, 2001)
XE, XC = equispaced(10), chebyshev(10)
PE = bary(XE, weights(XE), runge(XE), T)
PC = bary(XC, weights(XC), runge(XC), T)
assert abs(np.abs(PE - runge(T)).max() - 1.916) < 1e-3 and abs(np.abs(PC - runge(T)).max() - 0.1322) < 1e-4
SHIFT = 2.6

ALT = ("Two plots side by side over x from -1 to 1. In each, an accent bell curve, Runge's function, peaks at 1 at x = "
       "0. On the left, the polynomial through 11 equally spaced dots follows the bell in the middle but swings up to "
       "almost 2 near both ends. On the right, the polynomial through 11 Chebyshev dots, which crowd toward the ends, "
       "stays close to the bell everywhere.")


@figure("c1-itp-opening", size=(FULL, 2.2), aspect="auto", alt=ALT)
def opening(c):
    for s, x, p, name in [(0, XE, PE, "equispaced"), (SHIFT, XC, PC, "Chebyshev")]:
        c.axes(s - 1, s + 1, -0.5, 2.0, xlabel="", ylabel="", xticks=[s - 1, s, s + 1], yticks=[0, 1, 2],
               xticklabels=["-1", "0", "1"], yticklabels=["0", "1", "2"] if s == 0 else ["", "", ""],
               origin=(s - 1, -0.5), zero="", over=0.1, grid=True)
        c.curve([(s + t, y) for t, y in zip(T[::5], runge(T)[::5])], color="accent", width=style.CURVE)
        c.polyline([(s + t, y) for t, y in zip(T[::4], p[::4])], color="ink", width=style.VECTOR)
        for xi in x:
            c.point((s + xi, float(runge([xi])[0])), r=1.5)
        c.text((s, 2.05), f"11 {name} points", pos="above", size="footnotesize")
