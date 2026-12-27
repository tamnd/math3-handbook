"""P8, Chapter 1, fig:sgv-centring. The moment generating function of a random sign, before and after a shift.

Panel (a): cosh(l), the bound exp(l^2/2), and exp(K^2 l^2) with K^2 = 1/log 2, the bound from the norm. Panel (b): the
variable 1 + e with the values 0 and 2, the norm K = 2/sqrt(log 3) and the mean 1. Its moment generating function
(1 + exp(2l))/2 is above exp(K^2 l^2) for 0 < l < 0.3175. The program finds the crossing and checks the order.
"""

import math

from mhb.figlib import FULL, figure

KA = 1 / math.log(2)
KB = 4 / math.log(3)
assert math.isclose((1 + math.exp(4 / KB)) / 2, 2) and math.isclose(math.sqrt(KB), 1.908, rel_tol=1e-3)


def shifted(x):
    return (1 + math.exp(2 * x)) / 2


def bound(x):
    return math.exp(KB * x * x)


GRID = [i / 100 for i in range(-200, 201)]
assert all(math.cosh(x) <= math.exp(x * x / 2) <= math.exp(KA * x * x) for x in GRID)
lo, hi = 0.2, 0.5
for _ in range(60):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if shifted(m) > bound(m) else (lo, m)
CROSS = hi
assert math.isclose(CROSS, 0.31755, abs_tol=1e-4)
assert all((shifted(x) > bound(x)) == (0 < x < CROSS) for x in GRID if x != 0)
TOPA, TOPB = 5.0, 2.0

ALT = ("Two panels. (a) Three curves with the value 1 at 0: the solid curve of a random sign is the lowest, a dashed "
       "bound is close above it, and a dotted bound rises much faster. (b) The solid curve of the shifted variable "
       "has a positive slope at 0 and is above the dotted bound between 0 and a marked point.")


@figure("p8-sgv-centring", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def centring(a, b):
    def cut(f, xs, top):
        return [(x, f(x)) for x in xs if f(x) <= top]
    a.axes(-2.2, 2.2, 0, TOPA + 0.4, xlabel=r"\lambda", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[0, 1, 2, 3, 4, 5], origin=(-2.2, 0),
           over=0.0, zero="")
    a.curve(cut(lambda x: math.exp(KA * x * x), GRID, TOPA), color="series3", width=1.0, dash="dotted")
    a.curve(cut(lambda x: math.exp(x * x / 2), GRID, TOPA), color="series2", width=1.0, dash="dashed")
    a.curve(cut(math.cosh, GRID, TOPA), color="series1")
    a.label((1.75, math.cosh(1.75)), r"\cosh\lambda", pos="below right", size="footnotesize", color="series1")
    a.caption = r"a random sign, mean $0$"
    fine = [-0.4 + i / 400 for i in range(400)]
    b.axes(-0.4, 0.54, 0.6, TOPB + 0.1, xlabel=r"\lambda", ylabel="", xticks=[-0.4, -0.2, 0, 0.2, 0.4], yticks=[1, 1.5, 2],
           origin=(-0.4, 0.6), over=0.0, zero="")
    b.curve(cut(bound, fine, TOPB), color="series3", width=1.0, dash="dotted")
    b.curve(cut(shifted, fine, TOPB), color="series1")
    b.point((CROSS, bound(CROSS)), color="ink", r=1.6)
    b.label((CROSS, bound(CROSS)), r"\lambda = 0.3175", pos="below right", size="footnotesize")
    b.label((-0.36, bound(-0.36)), r"e^{K^2\lambda^2}", pos="right", size="footnotesize", color="series3", gap=4)
    b.label((-0.06, shifted(-0.06)), r"\frac{1}{2}(1 + e^{2\lambda})", pos="below right", size="footnotesize",
            color="series1")
    b.caption = r"the sign plus $1$, mean $1$"
