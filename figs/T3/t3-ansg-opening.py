"""T3, Chapter 8, fig:ansg-opening. psi(x; 163, a) minus x/162 for all 162 classes, 10^3 <= x <= 10^6.

The program checks for every x in the range, on both sides of each jump, that no class leaves the region |y| <= sqrt x.
It also checks the largest error 404.82 at x = 10^6, which belongs to the class 55."""
from math import sqrt

import numpy as np

from _anxf import mangoldt
from mhb.figlib import FULL, figure

N, Q = 10 ** 6, 163
LAMBDA = mangoldt(N)
worst, last, LINES = 0, {}, {}
for a in range(1, Q):
    n = np.arange(a, N + 1, Q)
    psi = np.cumsum(LAMBDA[n])
    m = n >= 1000
    before = np.r_[0, psi[:-1]] - n / (Q - 1)               # the value at the left of the jump at n
    after = psi - n / (Q - 1)
    worst = max(worst, (np.maximum(abs(before), abs(after))[m] / np.sqrt(n[m])).max())
    last[a] = psi[-1] - N / (Q - 1)
    X = np.linspace(1000, N, 400 if a == 1 else 56)
    LINES[a] = [(x / 1e5, float(psi[int((x - a) // Q)] - x / (Q - 1)) / 100) for x in X]
assert 0.5 < worst < 0.6
top = max(last, key=lambda a: abs(last[a]))
assert top == 55 and abs(abs(last[top]) - 404.82) < 0.005
ROOT = [(x, sqrt(1e5 * x) / 100) for x in np.linspace(0.01, 10, 120)]
ALT = ("Horizontal axis x up to a million, vertical axis from -1000 to 1000. A bundle of 162 thin zigzag lines around "
       "the height 0 grows wider to the right and ends between -405 and 405. One line, the class 1, is thick. Two "
       "dashed curves, plus and minus the root of x, enclose the bundle with a wide gap.")


@figure("t3-ansg-opening", size=(FULL * 0.95, 3.0), aspect="auto", alt=ALT)
def opening(c):
    for a in range(2, Q):
        c.curve(LINES[a], color="muted", width=0.25)
    c.curve(ROOT, color="ink", dash="dashed", width=0.9)
    c.curve([(x, -y) for x, y in ROOT], color="ink", dash="dashed", width=0.9)
    c.curve(LINES[1], color="accent", width=1.3)
    c.segment((0, 0), (10, 0), color="ink", width=0.5)
    c.axes(0, 10, -10, 10, xlabel="x", ylabel="", xticks=[2, 4, 6, 8, 10], origin=(0, -10), over=0.35, zero="",
           xticklabels=[r"200\,000", r"400\,000", r"600\,000", r"800\,000", r"1\,000\,000"], yticks=[-10, -5, 0, 5, 10],
           yticklabels=["-1000", "-500", "0", "500", "1000"])
    c.label((5, 7.07), r"\sqrt{x}", pos="above left", size="footnotesize")
    c.label((5, -7.07), r"-\sqrt{x}", pos="below left", size="footnotesize")
