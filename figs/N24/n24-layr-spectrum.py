"""N24, Chapter 5, fig:layr-spectrum. The eigenvalues of K on the ellipse with the half axes 1 and b.

They are -1/2 and -q^n/2, q^n/2 for n = 1, 2, ... with q = (1 - b)/(1 + b). The program compares them for b = 1/2 and
b = 1/4 with the eigenvalues of the matrix of the trapezoid rule with 64 nodes.
"""

import numpy as np

from mhb.figlib import FULL, figure

M = 8


def q(b):
    return (1 - b) / (1 + b)


for _b in (0.5, 0.25):
    _t = 2 * np.pi * np.arange(64) / 64
    _k = -_b / (2 * np.pi * (1 + _b ** 2 - (1 - _b ** 2) * np.cos(_t[:, None] + _t[None, :]))) * 2 * np.pi / 64
    _e = np.sort(np.linalg.eigvals(_k).real)
    _w = np.sort([-0.5] + [s * q(_b) ** n / 2 for n in range(1, 6) for s in (1, -1)])
    assert np.allclose(_e[:6], _w[:6], atol=1e-9) and np.allclose(_e[-5:], _w[-5:], atol=1e-9)
assert abs(q(0.5) / 2 - 1 / 6) < 1e-15
B = np.linspace(0, 1, 101)

ALT = ("Curves over the half axis b from 0 to 1. A horizontal line is at -1/2. Eight curves start at 1/2 for b = 0 and "
       "fall to 0 at b = 1, each lower than the one before. Eight curves below the axis are their mirror images and start "
       "at -1/2. A dashed vertical line is at b = 1/2. The six dots on it are at 1/6, 1/18, 1/54 and at the same negative numbers.")


@figure("n24-layr-spectrum", size=(FULL * 0.8, 2.8), aspect="auto", alt=ALT)
def spectrum(c):
    c.axes(0, 1, -0.5, 0.5, xlabel="b", ylabel=r"\lambda", xticks=[1], yticks=[-0.5, 0.5],
           xticklabels=["1"], yticklabels=[r"-\frac12", r"\frac12"], over=0.05, zero="")
    for n in range(1, M + 1):
        for s, col in ((1, "series1"), (-1, "series2")):
            c.curve([(b, s * q(b) ** n / 2) for b in B], color=col, width=1.2 if n < 4 else 0.6)
    c.segment((0, -0.5), (1, -0.5), color="ink", width=1.6)
    c.segment((0.5, -0.5), (0.5, 0.25), color="muted", width=0.6, dash="dashed")
    c.label((0.5, -0.5), r"b = \tfrac12", pos="below", size="footnotesize", gap=4)
    for n in (1, 2, 3):
        c.points([(0.5, s * q(0.5) ** n / 2) for s in (1, -1)], color="ink", r=1.6)
    for s, col in ((1, "series1"), (-1, "series2")):
        c.label((0.3, s * q(0.3) / 2), "n = 1", pos="above right" if s > 0 else "below right", size="scriptsize",
                color=col, gap=2)
