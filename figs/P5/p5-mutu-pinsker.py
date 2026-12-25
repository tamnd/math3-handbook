"""P5, Chapter 2, fig:mutu-pinsker. Pinsker's inequality for a coin against the fair coin.

Panel 1 shows d(a || 1/2) = 1 - h(a) and the parabola (2/ln 2)(a - 1/2)^2. Panel 2 shows the quotient, which is 1 in
the limit a = 1/2 and 2 ln 2 = 1.386 at the ends. The program checks these values and the numbers of the example.
"""

import numpy as np

from mhb.figlib import FULL, figure

C = 2 / np.log(2)


def d(a):
    return 1.0 + sum(float(t * np.log2(t)) for t in (a, 1 - a) if t > 0)


def parabola(a):
    return C * (a - 0.5) ** 2


def quotient(a):
    return 1.0 if a == 0.5 else d(a) / parabola(a)


GRID = np.linspace(0, 1, 201)
assert np.isclose(C, 2.885, atol=5e-4)
assert np.allclose([d(0.6), parabola(0.6), d(0.9), parabola(0.9)], [0.02905, 0.02885, 0.531, 0.462], atol=5e-4)
assert np.isclose(quotient(0), 2 * np.log(2)) and np.isclose(quotient(0), 1.386, atol=5e-4)
assert np.isclose(quotient(0.501), 1, atol=1e-4)
assert all(1 - 1e-9 <= quotient(a) <= 1.3863 for a in GRID)

ALT = ("Left: two curves shaped like a valley that touch at a = 0.5 with the height 0. The divergence reaches 1 at both "
       "ends, and the dashed parabola below it reaches 0.72. Right: the quotient is 1 at a = 0.5 and rises on both sides "
       "to 1.386 at the ends.")


@figure("p5-mutu-pinsker", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def pinsker(a, b):
    a.axes(0, 1, 0, 1.05, xlabel="a", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.07)
    a.curve([(x, d(x)) for x in GRID])
    a.curve([(x, parabola(x)) for x in GRID], color="ink", width=0.9, dash="dashed")
    a.label((0.5, 0.75), "d(a \\,\\Vert\\, \\frac12)", pos="center", color="accent")
    a.label((0.5, 0.3), "\\text{parabola}", pos="center", size="footnotesize")
    a.caption = "the divergence and the bound"
    b.axes(0, 1, 0, 1.5, xlabel="a", ylabel="", xticks=[0.5, 1], yticks=[1, 1.386], over=0.07)
    b.segment((0, 1), (1, 1), color="muted", width=0.5, dash="dashed")
    b.curve([(x, quotient(x)) for x in GRID])
    b.caption = "their quotient"
