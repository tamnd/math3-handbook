"""N3, Chapter 14, fig:sw-remez-error.

The error e^x - p_3*(x) of the best approximation of degree 3 to e^x on [-1, 1].

The method: the program solves the levelled system p(x_i) + (-1)^i E = e^(x_i) at the five reference points
-1, -0.6822, 0.0495, 0.7317, 1 by Gaussian elimination, and checks the coefficients, the level 0.0055284, and
that the largest error on a grid of 20001 points is within 1e-5 of the level.
"""

import math

from mhb.figlib import FULL, figure

REF = (-1.0, -0.6822, 0.0495, 0.7317, 1.0)


def solve(m, b):
    n = len(b)
    m = [row[:] + [bb] for row, bb in zip(m, b)]
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[piv] = m[piv], m[i]
        for r in range(i + 1, n):
            q = m[r][i] / m[i][i]
            m[r] = [u - q * v for u, v in zip(m[r], m[i])]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (m[i][n] - sum(m[i][j] * x[j] for j in range(i + 1, n))) / m[i][i]
    return x


SOL = solve([[x ** k for k in range(4)] + [(-1) ** i] for i, x in enumerate(REF)], [math.exp(x) for x in REF])
C, LEV = SOL[:4], SOL[4]


def err(x):
    return math.exp(x) - sum(c * x ** k for k, c in enumerate(C))


assert [round(c, 5) for c in C] == [0.99458, 0.99567, 0.54297, 0.17953]
assert abs(abs(LEV) - 0.0055284) < 5e-7
assert abs(max(abs(err(-1 + j / 10000)) for j in range(20001)) - abs(LEV)) < 1e-5
ALT = ("An error curve on [-1, 1] that swings between two dashed lines at heights plus and minus 0.0055. It touches "
       "them five times with alternating signs: at -1, near -0.68, near 0.05, near 0.73 and at 1.")


@figure("n3-sw-remez-error", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def remez_error(a):
    s = 1000
    a.axes(-1.1, 1.1, -7, 7, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[],
           xticklabels=["-1", "0", "1"], yticklabels=[])
    for v in (-1, 1):
        a.segment((-1, v * abs(LEV) * s), (1.1, v * abs(LEV) * s), color="muted", width=0.5, dash="dashed")
        a.label((1.1, v * abs(LEV) * s), f"{v * abs(LEV):+.7f}", pos="right", size="footnotesize", color="muted",
                math=False)
    a.function(lambda x: err(x) * s, -1, 1, n=400, color="series1", width=1.1)
    for x in REF:
        a.point((x, err(x) * s), r=1.6, color="series1")
