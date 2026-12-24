"""P1, Chapter 12, fig:gamblers-ruin. The gambler's ruin with the target N = 10: the ruin probability and the mean
length of the game against the start i, for the win probabilities p = 1/2, 0.45 and 0.4.

With q = 1 - p and rho = q/p, prop:gamblers-ruin gives the ruin probability r_i = (rho^i - rho^N)/(1 - rho^N) for
p != 1/2 and r_i = 1 - i/N for p = 1/2; the mean length is i(N - i) for p = 1/2 and i/(q - p) - (N/(q - p))(1 -
rho^i)/(1 - rho^N) otherwise. The program checks these against the first step equations, solved as linear systems
with numpy, and checks the values the text quotes: from i = 5 the ruin probability is 0.5, 0.7317 and 0.8836, and the
mean length is 25, 23.2 and 19.2.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

N = 10
PS = [0.5, 0.45, 0.4]
COLORS = ["series1", "series2", "series3"]


def ruin(i, p):
    if p == 0.5:
        return 1 - i / N
    rho = (1 - p) / p
    return (rho ** i - rho ** N) / (1 - rho ** N)


def length(i, p):
    if p == 0.5:
        return i * (N - i)
    q, rho = 1 - p, (1 - p) / p
    return i / (q - p) - N / (q - p) * (1 - rho ** i) / (1 - rho ** N)


def first_step(p):
    """Solve r_i = p r_{i+1} + q r_{i-1} and k_i = 1 + p k_{i+1} + q k_{i-1} for 0 < i < N."""
    A = np.eye(N - 1)
    for k in range(N - 1):
        if k + 1 < N - 1:
            A[k, k + 1] = -p
        if k > 0:
            A[k, k - 1] = -(1 - p)
    b = np.zeros(N - 1)
    b[0] = 1 - p
    return np.linalg.solve(A, b), np.linalg.solve(A, np.ones(N - 1))


for p in PS:
    r, m = first_step(p)
    assert np.allclose(r, [ruin(i, p) for i in range(1, N)]) and np.allclose(m, [length(i, p) for i in range(1, N)])
assert [round(ruin(5, p), 4) for p in PS] == [0.5, 0.7317, 0.8836]
assert [round(length(5, p), 1) for p in PS] == [25.0, 23.2, 19.2]
ALT = ("Two panels with the start i from 0 to 10 across. (a) Three falling curves of dots from 1 at i = 0 to 0 at "
       "i = 10: a straight line for p = 1/2, and higher bowed curves for p = 0.45 and 0.4. (b) Three humps of dots, "
       "zero at both ends; the highest, for p = 1/2, reaches 25 in the middle.")


@figure("p1-gamblers-ruin", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def gamblers_ruin(a, b):
    a.axes(0, N + 0.4, 0, 1.08, xlabel="i", ylabel="", xticks=[0, 5, 10], yticks=[0.5, 1], origin=(0, 0), zero="",
           over=0.0)
    b.axes(0, N + 0.4, 0, 27, xlabel="i", ylabel="", xticks=[0, 5, 10], yticks=[10, 20], origin=(0, 0), zero="",
           over=0.0)
    for p, col in zip(PS, COLORS, strict=True):
        r = [ruin(i, p) for i in range(N + 1)]
        m = [length(i, p) for i in range(N + 1)]
        a.path([(i, r[i]) for i in range(N + 1)], color=col, width=style.CONSTR)
        b.path([(i, m[i]) for i in range(N + 1)], color=col, width=style.CONSTR)
        for i in range(N + 1):
            a.point((i, r[i]), color=col, r=1.3)
            b.point((i, m[i]), color=col, r=1.3)
    a.label((6.3, 0.42), r"p = 1/2", pos="below left", color="series1", size="footnotesize")
    a.label((5.6, 0.66), r"0.45", pos="below left", color="series2", size="footnotesize")
    a.label((4.0, 0.94), r"0.4", pos="above", color="series3", size="footnotesize")
    a.caption = r"ruin probability $r_i$"
    b.label((5, 25), r"p = 1/2", pos="above", color="series1", size="footnotesize")
    b.caption = r"mean length $k_i$"
