"""A1, Chapter 9, fig:pagerank-convergence. The error of the power method for PageRank against the step number.

The web of fig:pagerank-web, G = alpha M + (1 - alpha)/8 J for alpha = 0.85, 0.95, 0.99, from x0 = 1/8. The error
is sum_i |x_i - r_i| with r the exact PageRank, plotted as log10 for k = 0, ..., 120. The pages 5 to 8 form a closed
class of period 2, so -alpha is an eigenvalue of G and the bound |lambda| <= alpha of prop:mk-pagerank-rate is met.
The method: the program iterates G, asserts that |lambda_2| = alpha, that the slope over the steps 40 to 100 is
log10 alpha, and that the error at step 100 is below 1e-7 for 0.85 and about 0.1 for 0.99.
"""

import math

import numpy as np

from mhb.figlib import figure, style

LINKS = {1: [2, 3], 2: [3, 4], 3: [1], 4: [3, 5], 5: [6, 7, 8], 6: [5], 7: [5], 8: [5]}
N, K = 8, 120
M = np.zeros((N, N))
for j, out in LINKS.items():
    for i in out:
        M[i - 1, j - 1] = 1 / len(out)
CASES = [(0.85, "ink"), (0.95, "muted"), (0.99, "accent")]
DATA = {}
for alpha, _ in CASES:
    G = alpha * M + (1 - alpha) / N * np.ones((N, N))
    lam = sorted(abs(np.linalg.eigvals(G)))
    assert abs(lam[-1] - 1) < 1e-12 and abs(lam[-2] - alpha) < 1e-9
    r = np.linalg.solve(np.eye(N) - alpha * M, (1 - alpha) / N * np.ones(N))
    x, err = np.ones(N) / N, []
    for _ in range(K + 1):
        err.append(float(np.abs(x - r).sum()))
        x = G @ x
    slope = (math.log10(err[100]) - math.log10(err[40])) / 60
    assert abs(slope - math.log10(alpha)) < 0.005, (alpha, slope)
    DATA[alpha] = [math.log10(e) for e in err]
assert -8 < DATA[0.85][100] < -7 and -1.1 < DATA[0.99][100] < -0.9
ALT = ("Three falling lines on a scale of powers of ten against the step number. The steepest, for 0.85, reaches "
       "about 10 to the -9 after 120 steps; the line for 0.99 falls only slightly.")


@figure("a1-pagerank-convergence", size=(4.2, 2.6), aspect="auto", alt=ALT)
def pagerank_convergence(c):
    c.axes(0, K + 2, -10.4, 0.6, xlabel="k", ylabel="", xticks=[0, 40, 80, 120], yticks=list(range(-10, 1, 2)),
           yticklabels=[rf"$10^{{{k}}}$" if k else "1" for k in range(-10, 1, 2)], grid=True, origin=(0, -10.4),
           zero="")
    c.text((0, 1.2), "error", pos="right", size="footnotesize")
    for alpha, color in CASES:
        c.polyline(list(enumerate(DATA[alpha])), color=color,
                   width=style.CURVE if color == "accent" else style.VECTOR)
        c.text((K + 2, DATA[alpha][K] + 0.4 * (alpha == 0.85)), rf"$\alpha = {alpha:g}$", pos="right", color=color, size="footnotesize")
