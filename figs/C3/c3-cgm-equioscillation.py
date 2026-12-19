"""C3, Chapter 12, fig:cgm-equioscillation. The scaled Chebyshev polynomial p of degree 3 for [a, b] = [1, 10]
attains its largest absolute value M = 1/T_3(11/9) on [a, b] at the four points x_j = (11 - 9 cos(j pi/3))/2, that is
1, 3.25, 7.75 and 10, with the signs +, -, +, -. A competitor q = p - x (x - 2)(x - 7)/1000 also has q(0) = 1. The
program checks that |q| < M at the first three points, so that p - q has the signs +, -, + there, and that p - q
has its zeros 0, 2 and 7 only, so it cannot change sign a third time in [1, 10]: |q(10)| > M."""

import math

from _arn import cheb
from mhb.figlib import WIDE, figure

A, B, K = 1.0, 10.0, 3
G = (B + A) / (B - A)
M = 1 / cheb(K, G)


def p(x):
    return cheb(K, (B + A - 2 * x) / (B - A)) / cheb(K, G)


def q(x):
    return p(x) - x * (x - 2) * (x - 7) / 1000


XJ = [(B + A - (B - A) * math.cos(j * math.pi / K)) / 2 for j in range(K + 1)]
assert [round(x, 2) for x in XJ] == [1, 3.25, 7.75, 10]
assert all(abs(p(x) - (-1) ** j * M) < 1e-14 for j, x in enumerate(XJ))
assert all(abs(q(x)) < M for x in XJ[:3]) and abs(q(XJ[3])) > M and abs(q(0) - 1) < 1e-15
assert [p(x) - q(x) > 0 for x in XJ[:3]] == [True, False, True]

ALT = ("The degree 3 polynomial p on x from 0 to 10 starts at 1 and swings between two dashed levels plus and "
       "minus M. It touches them at four marked points 1, 3.25, 7.75 and 10 with alternating signs. A grey "
       "competitor q starts at the same value 1 and stays inside the levels at the first three points. It crosses "
       "p at x = 2 and x = 7 and ends well below the lower level at x = 10.")


@figure("c3-cgm-equioscillation", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def equioscillation(c):
    c.axes(0, 10.4, -0.6, 1.05, xlabel="x", ylabel="", xticks=[0, 1, 3.25, 7.75, 10], yticks=[-0.5, 0, 0.5, 1],
           xticklabels=["0", "1", "3.25", "7.75", "10"], grid=False, over=0.25)
    for s in (1, -1):
        c.segment((A, s * M), (B, s * M), color="muted", width=0.5, dash="dashed")
    c.function(q, 0, 10, n=600, color="muted", width=0.9)
    c.function(p, 0, 10, n=600, color="accent", width=1.1)
    for x in XJ:
        c.point((x, p(x)), r=1.6, color="accent")
    for x in (2, 7):
        c.point((x, p(x)), r=1.5, color="ink", hollow=True)
    c.label((B, M), "M", pos="right", size="footnotesize")
    c.label((B, -M), "-M", pos="right", size="footnotesize")
    c.label((8.8, q(8.8)), "q", pos="below left", size="footnotesize", color="muted")
    c.label((5.6, p(5.6)), "p", pos="above left", size="footnotesize", color="accent")
