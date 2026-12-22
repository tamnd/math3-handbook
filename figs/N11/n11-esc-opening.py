"""N11, Chapter 6, fig:esc-opening. The Laplacian and the mixed derivative of xy sqrt(-log r) on the diagonal.

The formulas are eq:esc-counter-f and eq:esc-counter-mixed with xy/r^2 = 1/2. The program checks both against
difference quotients at one point and against the table of ex:esc-counter-numbers.
"""

import math

from mhb.figlib import FULL, figure


def laplacian(s):
    return 0.5 * (2 * s ** -0.5 + 0.25 * s ** -1.5)


def mixed(s):
    return s ** 0.5 - 0.5 * s ** -0.5 + 0.25 * (s ** -0.5 - 0.25 * s ** -1.5)


def u(x, y):
    return x * y * math.sqrt(-math.log(math.hypot(x, y)))


A, H = 0.05, 1e-4
S = -math.log(A * math.sqrt(2))
assert abs((4 * u(A, A) - u(A + H, A) - u(A - H, A) - u(A, A + H) - u(A, A - H)) / H ** 2 - laplacian(S)) < 1e-4
assert abs((u(A + H, A + H) - 2 * u(A + H, A - H) + u(A - H, A - H)) / (4 * H * H) - mixed(S)) < 1e-4
for D, F, M in ((2, 0.479, 2.02), (6, 0.271, 3.65), (12, 0.191, 5.21)):
    assert abs(laplacian(D * math.log(10)) - F) < 5e-4 and abs(mixed(D * math.log(10)) - M) < 6e-3

ALT = ("Two panels over the radius r from 10^-12 to 1/10 on a logarithmic scale. (a) A curve that rises slowly from "
       "0.19 to 0.69: it goes down to 0 as r goes to 0. (b) A curve that falls from 5.2 at 10^-12 to 1.3 at 1/10, "
       "with a dashed curve close above it.")


@figure("n11-esc-opening", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    ds = [1 + 11 * i / 200 for i in range(201)]
    for c, f, top, ys, name in ((one, laplacian, 0.8, [0, 0.25, 0.5, 0.75], r"-\Delta u"),
                                (two, mixed, 6, [0, 2, 4, 6], r"\partial_{12} u")):
        c.axes(-12, -1, 0, top, xlabel="r", ylabel=name, origin=(-12, 0), xticks=[-12, -9, -6, -3],
               xticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}"], yticks=ys, over=0.09 * top)
        c.path([(-d, f(d * math.log(10))) for d in ds], color="accent", width=1.3)
    two.path([(-d, math.sqrt(d * math.log(10))) for d in ds], color="muted", width=0.9, dash="dashed")
