"""C17, Chapter 4, fig:frdl-fenchel. Fenchel's duality as parallel lines.

f(x) = (x - 2)^2/2 and g(x) = |x|. The primal value is the least vertical distance f(x) - (-g(x)), here 3/2 at
x = 1. (a) For the slope -1 the tangent of f, 1/2 - (x - 1), and the line -x above -g are 3/2 apart; this is the
dual value -f*(-1) - g*(1). (b) For the slope -1/2 the two lines are 7/8 apart, a smaller dual value. The program
computes both values on grids.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return 0.5 * (x - 2) ** 2


def mg(x):
    return -abs(x)


XS = np.linspace(-20, 20, 400001)
PRIMAL = np.min(f(XS) - mg(XS))
assert abs(PRIMAL - 1.5) < 1e-8 and abs(XS[np.argmin(f(XS) - mg(XS))] - 1.0) < 1e-4


def dual(s):
    """The distance between the tangent line of slope s under f and the line of slope s over -g."""
    under = np.min(f(XS) - s * XS)          # f(x) >= s x + under
    over = np.max(mg(XS) - s * XS)          # -g(x) <= s x + over
    return under - over, under, over


D1, U1, O1 = dual(-1.0)
D2, U2, O2 = dual(-0.5)
assert abs(D1 - 1.5) < 1e-8 and abs(U1 - 1.5) < 1e-8 and abs(O1) < 1e-12
assert abs(D2 - 7 / 8) < 1e-8 and abs(U2 - 7 / 8) < 1e-8 and abs(O2) < 1e-12
assert abs(-(2 * (-1) + 0.5) - 1.5) < 1e-15          # -f*(-1) with f*(y) = 2y + y^2/2, and g*(1) = 0

ALT = ("Two panels with the same two curves: an upward parabola with its lowest point at x = 2, and an upside down "
       "V with its corner at the origin. (a) A tangent line of the parabola at x = 1 and a parallel line through the "
       "corner of the V, with a vertical bar of length 3/2 between the curves at x = 1. (b) Two parallel lines with "
       "a smaller slope, closer together.")


def base(p, yticks):
    p.view(-1.4, 4.4, -2.9, 3.2)
    p.axes(-1.0, 4.0, -2.4, 2.6, xlabel="x", ylabel="", xticks=[2, 3], yticks=yticks, zero="")
    p.label((0, 0), "0", pos="above right", size="footnotesize", gap=2.6)
    p.function(f, -0.4, 4.0, n=300, ymax=2.6, color="accent")
    p.function(mg, -1.0, 2.4, n=300, color="accent")
    p.label((3.6, f(3.6)), "f", pos="right", color="accent")
    p.label((2.3, mg(2.3)), "-g", pos="right", color="accent")


@figure("c17-frdl-fenchel", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def fenchel(a, b):
    base(a, [-2, -1, 1, 2])
    a.function(lambda x: U1 - x, -0.6, 3.4, n=2, color="ink", width=0.7)
    a.function(lambda x: O1 - x, -0.6, 2.6, n=2, color="ink", width=0.7, dash="dashed")
    a.segment((1.0, -1.0), (1.0, 0.5), color="ink", width=1.4)
    a.point((1.0, 0.5), r=1.4)
    a.point((1.0, -1.0), r=1.4)
    a.label((1.0, -0.55), r"\tfrac32", pos="right", size="footnotesize")
    a.caption = r"slope $-1$: the lines are $\frac32$ apart"
    base(b, [-2, -1, 2])
    b.function(lambda x: U2 - 0.5 * x, -0.6, 4.0, n=2, color="ink", width=0.7)
    b.function(lambda x: O2 - 0.5 * x, -0.6, 4.0, n=2, color="ink", width=0.7, dash="dashed")
    b.segment((1.5, -0.75), (1.5, U2 - 0.75), color="ink", width=1.4)
    b.label((1.5, -0.45), r"\tfrac78", pos="right", size="footnotesize")
    b.caption = r"slope $-\frac12$: the lines are $\frac78$ apart"
