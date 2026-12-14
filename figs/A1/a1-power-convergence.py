"""A1, Chapter 8, fig:power-convergence. The error of the power method on a scale of powers of 10.

For A = [[4, 1], [2, 3]] from (1, 0) (ratio 2/5), for B = [[2, 1, 0], [1, 3, 1], [0, 1, 2]] from (1, 0, 0) (ratio 2/4)
and for G = [[0.95, 0.05], [0.05, 0.95]] from (1, 0) (ratio 0.9/1), the distance from x_k/|x_k| to the nearest unit
eigenvector q of the largest eigenvalue, for k = 0, ..., 30, plotted as log10. The method: the program iterates in
floating point (normalising at each step), and asserts that the slope over the steps 10 to 20 is log10 of the ratio.
"""

import math

import numpy as np

from mhb.figlib import figure, style

CASES = [
    ("A", np.array([[4.0, 1.0], [2.0, 3.0]]), np.array([1.0, 0.0]), np.array([1.0, 1.0]), 0.4, "ink"),
    ("B", np.array([[2.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]]), np.array([1.0, 0.0, 0.0]),
     np.array([1.0, 2.0, 1.0]), 0.5, "muted"),
    ("G", np.array([[0.95, 0.05], [0.05, 0.95]]), np.array([1.0, 0.0]), np.array([1.0, 1.0]), 0.9, "accent"),
]
K = 30


def errors(M, x, q):
    q = q / np.linalg.norm(q)
    out = []
    for _ in range(K + 1):
        u = x / np.linalg.norm(x)
        out.append(min(np.linalg.norm(u - q), np.linalg.norm(u + q)))
        x = M @ u
    return out


DATA = {}
for name, M, x0, q, ratio, _ in CASES:
    assert np.allclose(M @ q, max(np.linalg.eigvals(M).real) * q)
    e = errors(M, x0, q)
    slope = (math.log10(e[20]) - math.log10(e[10])) / 10
    assert abs(slope - math.log10(ratio)) < 0.01, (name, slope)
    DATA[name] = [math.log10(t) for t in e]
assert -13 < DATA["A"][K] < -11 and -2 < DATA["G"][K] < -1
ALT = ("Three falling lines on a scale of powers of ten against the step number. The steepest reaches about 10 to "
       "the -12 after 30 steps, the middle one 10 to the -9, and the flattest only about 10 to the -1.5.")


@figure("a1-power-convergence", size=(4.2, 2.6), aspect="auto", alt=ALT)
def power_convergence(c):
    c.axes(0, 31, -13, 0.6, xlabel="k", ylabel="", xticks=[0, 10, 20, 30], yticks=list(range(-12, 1, 2)),
           yticklabels=[rf"$10^{{{k}}}$" if k else "1" for k in range(-12, 1, 2)], grid=True, origin=(0, -13),
           zero="")
    c.text((0, 1.3), "error", pos="right", size="footnotesize")
    for name, _M, _x, _q, ratio, color in CASES:
        pts = list(enumerate(DATA[name]))
        c.polyline(pts, color=color, width=style.CURVE if color == "accent" else style.VECTOR)
        c.text((K + 0.5, DATA[name][K]), rf"${name}$, ${ratio:g}$", pos="right", color=color, size="footnotesize")
