"""N3, Chapter 10, fig:asc-equicontinuous-delta.

Three functions f_c(x) = 0.6 sin(1.5 x + c) + 0.9 c on [0, 2 pi], for c = 0, 1, 2. Each has slopes at most
L = 1, so one delta = epsilon / L serves all of them at every point. With epsilon = 0.3 the boxes
[x0 - delta, x0 + delta] x [f(x0) - epsilon, f(x0) + epsilon] at x0 = 1.6 and x0 = 4.4 have the same size for each
function, and each graph leaves its box through the two vertical sides.

The method: the program checks the Lipschitz bound by the derivative, and checks on samples that each graph stays
inside each box over [x0 - delta, x0 + delta].
"""

import math

from mhb.figlib import FULL, figure

CS = (0, 1, 2)
COLS = ("series1", "series2", "series3")
EPS = 0.3
L = 1.0
DELTA = EPS / L
X0S = (1.6, 4.4)


def f(c, x):
    return 0.6 * math.sin(1.5 * x + c) + 0.9 * c


assert 0.6 * 1.5 <= L
for c in CS:
    for x0 in X0S:
        for i in range(201):
            x = x0 - DELTA + 2 * DELTA * i / 200
            assert abs(f(c, x) - f(c, x0)) < EPS
XS = [2 * math.pi * i / 600 for i in range(601)]
ALT = ("Three wavy curves at different heights over x from 0 to 2 pi. At two places, x near 1.6 and x near 4.4, each "
       "curve has a small rectangle around it, all of the same width and height. Each curve crosses its rectangle "
       "from the left side to the right side without touching the top or the bottom.")


@figure("n3-asc-equicontinuous-delta", size=(FULL * 0.7, 2.4), aspect="auto", alt=ALT)
def boxes(c):
    c.view(-0.4, 6.9, -0.95, 2.75)
    c.axes(0, 2 * math.pi, -0.9, 2.5, xlabel="x", ylabel="", xticks=[X0S[0], X0S[1]],
           xticklabels=["x_0", ""], yticks=())
    # The box at x_1 reaches below the axis, so the tick label x_1 sits under the box.
    c.label((X0S[1], 0), "x_1", pos="below", size="footnotesize", gap=7.5)
    for cc, col in zip(CS, COLS):
        c.curve([(x, f(cc, x)) for x in XS], color=col, width=0.8)
        for x0 in X0S:
            y0 = f(cc, x0)
            c.polyline([(x0 - DELTA, y0 - EPS), (x0 + DELTA, y0 - EPS), (x0 + DELTA, y0 + EPS),
                        (x0 - DELTA, y0 + EPS), (x0 - DELTA, y0 - EPS)], color=col, width=0.4)
    x0, y0 = X0S[1], f(2, X0S[1])
    c.label((x0 + DELTA, y0), r"2\varepsilon", pos="right", size="scriptsize")
    c.label((x0, y0 + EPS), r"2\delta", pos="above", size="scriptsize")
