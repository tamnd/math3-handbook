"""P1, Chapter 3, fig:rv-cdf-discrete. The distribution function of the number of heads in three tosses.

F(x) = P(X <= x) is 0 left of 0, then 1/8, 4/8, 7/8 and 1, with jumps 1/8, 3/8, 3/8 and 1/8 at 0, 1, 2 and 3. At each
jump the value is the upper one (a full dot), so F is continuous from the right. The program computes the jumps from
the binomial counts and checks that the steps add up to 1.
"""

from fractions import Fraction
from math import comb

from mhb.figlib import WIDE, figure, style

P = [Fraction(comb(3, k), 8) for k in range(4)]
F = [sum(P[: k + 1]) for k in range(4)]
assert F == [Fraction(1, 8), Fraction(4, 8), Fraction(7, 8), 1]

ALT = ("A step function on axes from -1 to 4. It is 0 left of 0 and jumps up at 0, 1, 2 and 3 to the heights 1/8, "
       "4/8, 7/8 and 1. At each jump a full dot sits on the upper step and a hollow dot on the lower one. A brace at "
       "x = 2 marks the jump 3/8.")

S = 2.4           # the scale of the vertical axis


@figure("p1-cdf-discrete", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def cdf(c):
    c.axes(-1.2, 4.3, 0, S, xlabel="x", ylabel="F(x)", xticks=[-1, 0, 1, 2, 3, 4], yticks=[S * float(v) for v in F],
           yticklabels=[r"\tfrac18", r"\tfrac48", r"\tfrac78", "1"], origin=(-1.2, 0), zero="")
    xs = [-1.2, 0, 1, 2, 3, 4.3]
    vals = [0] + [float(v) for v in F]
    for k in range(5):
        c.curve([(xs[k], S * vals[k]), (xs[k + 1], S * vals[k])], color="accent")
    for k in range(4):
        c.helper((k, S * vals[k]), (k, S * vals[k + 1]))
        c.point((k, S * vals[k]), hollow=True, color="accent")
        c.point((k, S * vals[k + 1]), color="accent")
    c.brace((2.12, S * vals[3]), (2.12, S * vals[2]), r"\tfrac38", size="footnotesize")
    c.construction((-1.2, S), (4.3, S), dash="dashed")
