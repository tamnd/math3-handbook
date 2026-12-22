"""N9, Chapter 4, fig:pgn-perron. Subharmonic functions below the data y_1^2 on the unit circle, on the line x_2 = 0.

The functions are max(0, |x_1| - 1/4), x_1^2, the lifts (s^2 + x_1^2)/2 of x_1^2 on the discs of radius s = 0.5 and 0.8,
and the solution (1 + x_1^2)/2. The program checks the order of the functions and that the data are not exceeded.
"""

import math

from mhb.figlib import WIDE, figure


def corner(x):
    return max(0.0, abs(x) - 0.25)


def lift(s, x):
    return (s * s + x * x) / 2 if abs(x) < s else x * x


def solution(x):
    return (1 + x * x) / 2


XS = [-1 + i / 100 for i in range(201)]
for x in XS:
    assert corner(x) <= x * x + 1e-12 and x * x <= lift(0.5, x) + 1e-12
    assert lift(0.5, x) <= lift(0.8, x) + 1e-12 and lift(0.8, x) <= solution(x) + 1e-12
assert all(corner(math.cos(k / 20)) <= math.cos(k / 20) ** 2 + 1e-12 for k in range(126))
assert solution(1) == 1 and lift(0.8, 0) == 0.8 ** 2 / 2

ALT = ("Five graphs over the interval from -1 to 1. The lowest is flat at 0 in the middle with two corners. Above it "
       "lies a parabola, then two graphs that are flatter bowls in the middle and join the parabola at 0.5 and at "
       "0.8. The thick top graph is a bowl from 1 down to 1/2 at 0.")


@figure("n9-pgn-perron", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-1, 1, 0, 1.05, xlabel="x_1", ylabel="", xticks=[-1, -0.5, 0.5, 1], yticks=[1],
           xticklabels=["-1", r"-\frac12", r"\frac12", "1"], yticklabels=["1"], over=0.07, zero="0")
    c.path([(x, corner(x)) for x in XS], color="muted", width=0.9)
    c.path([(x, x * x) for x in XS], color="ink", width=0.9)
    c.path([(-0.5 + i / 50, lift(0.5, -0.5 + i / 50)) for i in range(51)], color="accent", width=0.9)
    c.path([(-0.8 + i / 50, lift(0.8, -0.8 + i / 50)) for i in range(81)], color="accent", width=0.9)
    c.path([(x, solution(x)) for x in XS], color="accent", width=2.0)
    c.label((0, 0.5), "u", pos="above right", size="footnotesize", color="accent", gap=5)
    c.label((0, lift(0.8, 0)), "0.8", pos="below right", size="scriptsize", color="accent", gap=2)
    c.label((0, lift(0.5, 0)), "0.5", pos="above right", size="scriptsize", color="accent", gap=2)
