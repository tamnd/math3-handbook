"""D5, Chapter 13, fig:ldec-johnson. The function J_2(delta) = (1 - sqrt(1 - 2 delta))/2 between delta/2 and delta.

The program checks delta/2 < J < delta at 499 points, and J(1/2) = 1/2.
"""

from math import sqrt

from mhb.figlib import FULL, figure


def j(d):
    return (1 - sqrt(max(0.0, 1 - 2 * d))) / 2


XS = [k / 1000 for k in range(1, 500)]
assert all(d / 2 < j(d) < d for d in XS) and j(0.5) == 0.5
PTS = [0.0] + XS[:480] + [0.48 + k / 10000 for k in range(1, 201)]

ALT = ("The relative distance from 0 to 0.5 across and the relative radius from 0 to 0.5 upward. A straight line ends at "
       "0.25 and another at 0.5. The curve of the Johnson bound starts near the lower line and rises to meet the upper "
       "line at 0.5.")


@figure("d5-ldec-johnson", size=(FULL * 0.62, 2.8), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 0.52, 0, 0.53, xlabel=r"\delta", ylabel="", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], yticks=[0, 0.25, 0.5],
           yticklabels=["0", "0.25", "0.5"], over=0.02)
    c.curve([(0, 0), (0.5, 0.25)], color="ink", width=0.9, dash="dashed")
    c.curve([(0, 0), (0.5, 0.5)], color="ink", width=0.9)
    c.curve([(d, j(d)) for d in PTS], color="accent", width=1.6)
    c.label((0.5, 0.25), r"\delta/2", pos="right", size="footnotesize")
    c.label((0.3, 0.3), r"\delta", pos="above left", size="footnotesize")
    c.label((0.43, j(0.43)), r"J_2(\delta)", pos="below right", size="footnotesize", color="accent")
