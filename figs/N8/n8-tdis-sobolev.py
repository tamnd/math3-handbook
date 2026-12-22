"""N8, Chapter 8, fig:tdis-sobolev. The weights (1 + xi^2)^s of the Sobolev norms.

The curves are drawn for s = -1, 0, 1, 2 on [-2, 2], cut at the height 6. At xi = 1 they have the values 1/2, 1, 2, 4.
"""

import math

from mhb.figlib import FULL, figure


def w(s, x):
    return (1 + x * x) ** s


assert [w(s, 1) for s in (-1, 0, 1, 2)] == [0.5, 1, 2, 4]
CUT = math.sqrt(math.sqrt(6) - 1)
assert abs(w(2, CUT) - 6) < 1e-12

ALT = ("Four curves through the point (0, 1). For s = -1 the curve falls to 0.2 at the ends of the interval from -2 to "
       "2, for s = 0 it is the constant 1, for s = 1 a parabola that reaches 5, and for s = 2 a steeper curve that "
       "leaves the picture at the height 6. Dots mark the values 1/2, 1, 2 and 4 at 1.")
assert w(-1, 2) == 0.2 and w(1, 2) == 5


@figure("n8-tdis-sobolev", size=(FULL * 0.7, 2.4), aspect="auto", alt=ALT)
def sobolev(c):
    c.axes(-2, 2, 0, 6.2, xlabel=r"\xi", ylabel="", xticks=[-2, -1, 1, 2], yticks=[2, 4], over=0.2)
    c.function(lambda x: w(2, x), -CUT, CUT, n=200, color="accent", width=1.2)
    c.function(lambda x: w(1, x), -2, 2, n=200, color="ink", width=1.1)
    c.function(lambda x: w(0, x), -2, 2, n=2, color="muted", width=1.0)
    c.function(lambda x: w(-1, x), -2, 2, n=200, color="ink", dash="dashed", width=1.1)
    for s in (-1, 0, 1, 2):
        c.point((1, w(s, 1)), color="accent" if s == 2 else "ink")
    c.label((1.1, 4.6), "s=2", pos="right", size="footnotesize", color="accent")
    c.label((1.6, 3.5), "s=1", pos="right", size="footnotesize")
    c.label((2, 1), "s=0", pos="right", size="footnotesize", color="muted")
    c.label((-1.5, 0.66), "s=-1", pos="center", size="footnotesize")
