"""P3, Chapter 5, fig:wconv-portmanteau. The closed set and open set inequalities for N(0, s^2) as s tends to 0.

The laws mu_s = N(0, s^2) for s = 0.5, 0.2 and 0.08 tend weakly to the point mass at 0. Panel (a) shades the
closed set F = [0, 1]: mu_s(F) = Phi(1/s) - 1/2 tends to 1/2, while the limit gives F the mass 1. Panel (b) shades
the open set G = (0, 1): mu_s(G) is the same number, while the limit gives G the mass 0. The program checks the
values of mu_s(F) against the error function and that they increase to 1/2.
"""

import math

from mhb.figlib import FULL, figure

SS = (0.5, 0.2, 0.08)


def dens(s):
    return lambda x: math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def mass(s):
    return 0.5 * math.erf(1 / (s * math.sqrt(2)))


VALS = [mass(s) for s in SS]
assert VALS[0] < VALS[1] <= VALS[2] <= 0.5 and abs(VALS[0] - 0.4772) < 1e-4
YM = 2.0

ALT = ("Two panels over -1 to 1.5 with three bell curves of shrinking width, the narrowest clipped at height 2. "
       "The limit is the point mass at 0. (a) The closed interval from 0 to 1 is shaded, with filled dots at its "
       "end points; the point mass at 0 lies in the set. (b) The open interval from 0 to 1 is shaded, with hollow "
       "dots at its end points; the point mass at 0 lies outside the set.")


def draw(c, closed):
    c.axes(-1, 1.5, 0, YM, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[1, 2], origin=(-1, 0), over=0.3)
    c.region([(0, 0), (0, YM), (1, YM), (1, 0)], color="series2")
    for s, w in zip(SS, (0.5, 0.6, 0.7)):
        c.function(dens(s), -1, 1.5, n=400, ymax=YM, color="series1", width=w)
    c.point((0, 0), hollow=not closed, color="series2", r=2.2)
    c.point((1, 0), hollow=not closed, color="series2", r=2.2)
    c.label((1.05, 1.5), r"F = [0, 1]" if closed else r"G = (0, 1)", pos="right", size="footnotesize")


@figure("p3-wconv-portmanteau", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def portmanteau(a, b):
    draw(a, True)
    a.caption = r"closed: $\mu_s(F) \to \frac12 < 1$"
    draw(b, False)
    b.caption = r"open: $\mu_s(G) \to \frac12 > 0$"
