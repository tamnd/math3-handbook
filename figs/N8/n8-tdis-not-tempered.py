"""N8, Chapter 8, fig:tdis-not-tempered. The function e^x on test functions that tend to 0.

psi(x) = e^(4 - 1/(x(1-x))) on (0, 1) has the maximum 1 at 1/2. The test functions are
phi_k(x) = e^(-k/2) psi(x - k), k = 0..4. The area under e^x phi_k is e^(k/2) times the integral of e^x psi, which is
0.6389 by the trapezoid rule; for k = 2, 4, 6, 8 it is 1.7367, 4.7207, 12.8323, 34.8818.
"""

import math

from mhb.figlib import FULL, figure


def psi(x):
    return math.exp(4 - 1 / (x * (1 - x))) if 0 < x < 1 else 0.0


def phi(k, x):
    return math.exp(-k / 2) * psi(x - k)


N = 4000
AREA = sum(math.exp(j / N) * psi(j / N) for j in range(1, N)) / N
assert round(AREA, 4) == 0.6389
assert [round(math.exp(k / 2) * AREA, 4) for k in (2, 4, 6, 8)] == [1.7367, 4.7207, 12.8323, 34.8818]
assert psi(0.5) == 1
TOP = max(math.exp(x / 1000) * phi(4, x / 1000) for x in range(4000, 5001))
assert 12 < TOP < 13

ALT = ("Two panels. Left: five bumps on the intervals from k to k+1 for k from 0 to 4, with the heights 1, 0.61, 0.37, "
       "0.22 and 0.14. Right: the same bumps multiplied by the exponential function; their heights grow from about "
       "1.7 to about 12.4 and their areas are shaded.")
assert [round(math.exp(-k / 2), 2) for k in range(5)] == [1, 0.61, 0.37, 0.22, 0.14]
assert round(max(math.exp(x / 1000) * phi(0, x / 1000) for x in range(1001)), 1) == 1.7
assert round(TOP, 1) == 12.4


@figure("n8-tdis-not-tempered", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def nottempered(left, right):
    left.axes(0, 5, 0, 1.15, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1], over=0.25)
    right.axes(0, 5, 0, 13.5, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[5, 10], over=0.25)
    for k in range(5):
        xs = [k + j / 100 for j in range(101)]
        left.curve([(x, phi(k, x)) for x in xs], color="ink", width=1.0)
        pts = [(x, math.exp(x) * phi(k, x)) for x in xs]
        right.region(pts, color="accent")
        right.curve(pts, color="accent", width=1.0)
    left.label((0.8, 0.95), r"\varphi_0", pos="right", size="footnotesize")
    left.label((4.5, 0.16), r"\varphi_4", pos="above", size="footnotesize")
    right.label((4.25, 11), r"e^x \varphi_4", pos="left", size="footnotesize", color="accent")
