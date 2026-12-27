"""N15, Chapter 1, fig:hsev-torus. The grid on the torus, and the error of Cauchy's integral for even N.

The function is 1/(3 - z - w), the torus is the unit torus, and the point is (1/2, 1/2). The program computes the sums
and checks the four errors of the text and the limit 1 of the ratio to 2^(-N).
"""

import numpy as np

from mhb.figlib import FULL, figure


def error(n):
    p = np.exp(2j * np.pi * np.arange(n) / n)
    a, b = np.meshgrid(p, p)
    return abs(np.mean(a / (a - 0.5) * b / (b - 0.5) / (3 - a - b)) - 0.5)


NS = np.arange(4, 33, 2)
ERR = np.array([error(n) for n in NS])
for n, want in ((4, 0.1059), (8, 0.00480), (16, 1.6e-5), (32, 2.3e-10)):
    assert np.allclose(error(n), want, rtol=0.02)
assert np.allclose(ERR[-1] * 2.0 ** 32, 1, atol=0.01)

S = 3.6
ALT = ("Left: a square whose sides are the angles theta1 and theta2 from 0 to 2 pi. An 8 by 8 grid of dots starts at the "
       "lower left corner. Arrows on opposite sides show that they are glued. Right: a chart with N from 4 to 32 across "
       "and the error from 1 to 10 to the minus 10 upward on a logarithmic scale. Fifteen dots go down close to a "
       "straight line, which is 2 to the minus N.")


def height(e):
    return S * (1 + np.log10(e) / 10)


@figure("n15-hsev-torus", size=(FULL, 2.35), panels=2, alt=ALT)
def torus(a, b):
    a.view(-0.75, 4.2, -0.75, 4.1)
    b.view(-0.95, 4.35, -0.75, 4.1)
    a.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=0.8)
    a.points([(S * i / 8, S * j / 8) for i in range(8) for j in range(8)], color="accent", r=1.6)
    for y in (0, S):
        a.arrow((S * 0.42, y), (S * 0.565, y), color="ink", width=0.9)
    for x in (0, S):
        a.arrow((x, S * 0.42), (x, S * 0.565), color="ink", width=0.9)
    a.label((S, 0), r"2\pi", pos="below", size="footnotesize")
    a.label((0, S), r"2\pi", pos="left", size="footnotesize")
    a.label((0, 0), "0", pos="below left", size="footnotesize")
    a.label((S / 2, 0), r"\theta_1", pos="below", gap=4)
    a.label((0, S / 2), r"\theta_2", pos="left", gap=4)
    b.path([(0, 0), (S + 0.3, 0)], width=0.6, arrow="->")
    b.path([(0, 0), (0, S + 0.3)], width=0.6, arrow="->")
    b.label((S + 0.3, 0), "N", pos="right", gap=2)
    for n in (8, 16, 24, 32):
        b.tick((S * n / 32, 0), (0, 1))
        b.label((S * n / 32, 0), str(n), pos="below", size="footnotesize")
    for k in (0, 2, 4, 6, 8, 10):
        b.tick((0, height(10.0 ** -k)), (1, 0))
        b.label((0, height(10.0 ** -k)), "1" if k == 0 else f"10^{{-{k}}}", pos="left", size="footnotesize")
    b.segment((0, S), (S, height(2.0 ** -32)), color="muted", width=0.7)
    b.label((S * 20 / 32, height(2.0 ** -20)), "2^{-N}", pos="above right", color="muted", gap=5)
    b.points([(S * n / 32, height(e)) for n, e in zip(NS, ERR)], color="accent", r=1.8)
    a.caption, b.caption = "$N = 8$", "error"
