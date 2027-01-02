"""C21, Chapter 6, fig:bayg-signaling. Separating and pooling equilibria of the job market.

The type theta of the worker pays e/theta for the education e, so her indifference lines are w = c + e/theta. The
program checks in exact arithmetic on the grid e = k/100 the two ranges of prop:bayg-spence with the beliefs
mu = 0 off the path: a separating pair (0, e*) is an equilibrium exactly for e* in [1, 2], and a pooling level
e_p exactly for e_p in [0, 1/2]. It checks that the lines of the types 1 and 2 through (0, 1) meet the wage 2 at
e = 1 and e = 2, and that the line of the type 1 meets the wage 3/2 at e = 1/2.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def separating(es):
    """Whether e_1 = 0, e_2 = es with the wages 1, 2 and wage 1 off the path is an equilibrium."""
    t1 = 1 >= 2 - es and 1 >= 1 - 0          # the type 1 gains nothing at es or off the path
    t2 = 2 - es / 2 >= 1                      # the type 2 gains nothing at 0 or off the path (wage 1, cost >= 0)
    return es > 0 and t1 and t2


def pooling(ep):
    """Whether both types at ep with the wage 3/2 and wage 1 off the path is an equilibrium."""
    return all(F(3, 2) - ep / th >= 1 for th in (1, 2))


GRID = [F(k, 100) for k in range(301)]
assert [e for e in GRID if separating(e)] == [e for e in GRID if 1 <= e <= 2]
assert [e for e in GRID if pooling(e)] == [e for e in GRID if e <= F(1, 2)]
line = lambda th, e: 1 + e / th               # the indifference line of the type th through (0, 1)
assert line(1, F(1)) == 2 and line(2, F(2)) == 2 and line(1, F(1, 2)) == F(3, 2)

ALT = ("Two graphs with the education e across from 0 to 2.4 and the wage w up from 0 to 2.3, and dashed "
       "horizontal lines at the wages 1, 3/2 and 2. Left: two lines start at (0, 1); the steeper one, labelled "
       "type 1, reaches the wage 2 at e = 1, and the flatter one, labelled type 2, reaches it at e = 2. The piece "
       "of the line w = 2 between e = 1 and e = 2 is thick and has dots at both ends. Right: the line of the type 1 "
       "from (0, 1) reaches the wage 3/2 at e = 1/2, and the piece of the line w = 3/2 from e = 0 to e = 1/2 is "
       "thick with dots at both ends.")

WAGES = (1, 1.5, 2)


def frame(p):
    p.view(-0.1, 2.75, -0.1, 2.45)
    p.axes(0, 2.4, 0, 2.2, xlabel="e", ylabel="w", xticks=(0.5, 1, 2), yticks=WAGES,
           xticklabels=(r"\tfrac12", "1", "2"), yticklabels=("1", r"\tfrac32", "2"), over=0.15)
    for w in WAGES:
        p.segment((0, w), (2.4, w), color="muted", width=0.5, dash="dashed")


@figure("c21-bayg-signaling", size=(FULL, 2.4), panels=2, alt=ALT)
def signaling(a, b):
    frame(a)
    a.segment((0, 1), (1.2, 2.2), color="ink", width=0.9)
    a.segment((0, 1), (2.4, 2.2), color="ink", width=0.9)
    a.label((1.2, 2.2), r"\text{type } 1", pos="left", gap=4, size="footnotesize")
    a.label((2.4, 2.2), r"\text{type } 2", pos="right", gap=3, size="footnotesize")
    a.curve([(1, 2), (2, 2)], width=1.6)
    a.points([(1, 2), (2, 2)], r=1.8)
    a.caption = "separating"

    frame(b)
    b.segment((0, 1), (1.2, 2.2), color="ink", width=0.9)
    b.label((1.2, 2.2), r"\text{type } 1", pos="right", gap=4, size="footnotesize")
    b.curve([(0, 1.5), (0.5, 1.5)], width=1.6)
    b.points([(0, 1.5), (0.5, 1.5)], r=1.8)
    b.caption = "pooling"
