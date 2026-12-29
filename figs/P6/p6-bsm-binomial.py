"""P6, Chapter 11, fig:bsm-binomial. One step of a tree and its state prices.

(a) The stock at 100 goes to 120 or to 90, with the state prices 1/3 and 2/3 for the rate 0, and the call with the
strike 100 pays 20 or 0. (b) The plane of the gains (g_u, g_d) in the two states. The closed positive quadrant is
shaded, the gains xi (20, -10) of the portfolios of xi shares bought with borrowed money form a line through 0, and
the vector q = (1/3, 2/3), drawn 15 times longer, is orthogonal to it. The program checks the state prices, the
price 20/3 and the orthogonality.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

QU = Fraction(100 - 90, 120 - 90)
QD = 1 - QU
assert QU == Fraction(1, 3) and 120 * QU + 90 * QD == 100 and 20 * QU == Fraction(20, 3)
assert 20 * QU - 10 * QD == 0

ALT = ("Two panels. The first one shows a tree with one root at the left, labelled S_0 = 100, and two branches to the "
       "right: the upper branch ends at 120 with the call paying 20 and carries q_u = 1/3, the lower branch ends at 90 "
       "with the call paying 0 and carries q_d = 2/3. The second one shows two axes for the gains g_u and g_d, a "
       "shaded upper right quadrant, a line through the origin falling from the upper left to the lower right that "
       "touches the quadrant only at the origin, and an arrow from the origin to the upper right at a right angle "
       "to the line.")


@figure("p6-bsm-binomial", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1), alt=ALT)
def binomial(a, b):
    a.view(-0.4, 1.6, 0, 10)
    root, up, down = (0, 5), (1, 8.5), (1, 1.5)
    a.segment(root, up, color="ink")
    a.segment(root, down, color="ink")
    for p in (root, up, down):
        a.point(p, color="series1", r=1.8)
    a.label(root, "S_0 = 100", pos="left")
    a.label(up, r"120, \ (S_1 - 100)^+ = 20", pos="right")
    a.label(down, r"90, \ (S_1 - 100)^+ = 0", pos="right")
    a.label((0.5, 6.75), r"q_u = 1/3", pos="above left")
    a.label((0.5, 3.25), r"q_d = 2/3", pos="below left")
    b.view(-25, 25, -15, 15)
    b.region([(0, 0), (24, 0), (24, 14), (0, 14)], color="series3", k=0.85)
    b.axes(-25, 25, -15, 15, xlabel="g_u", ylabel="g_d", xticks=(), yticks=(), over=1.5, zero="")
    b.path([(-25, 12.5), (25, -12.5)], color="series1", width=1.0)
    b.label((20, -10), r"\xi (20, -10)", pos="below left")
    b.arrow((0, 0), (5, 10), color="series2", label=r"15 q", pos="right")
    b.right_angle((0, 0), (-10, 5), (5, 10))
