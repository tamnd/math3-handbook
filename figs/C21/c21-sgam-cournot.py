"""C21, Chapter 1, fig:sgam-cournot. The best responses of two Cournot firms.

With a = 10, b = 1 and c = 1 the best response of firm i to the quantity q_j of the other firm is
max((9 - q_j)/2, 0). The program checks that the two lines q_1 = (9 - q_2)/2 and q_2 = (9 - q_1)/2 meet only at
(3, 3), and that there the price is 4 and the profit of each firm is 9.
"""

from fractions import Fraction as F

from mhb.figlib import figure

a, b, c = 10, 1, 1
br = lambda qj: max(F(a - c) / (2 * b) - F(qj, 2), 0)
q = F(3)
assert br(q) == q
# the fixed points of q1 = br(q2), q2 = br(q1) on [0, 9]: q1 = br(br(q1)) is affine with slope 1/4 there
assert all((br(br(F(k, 10))) == F(k, 10)) == (k == 30) for k in range(91))
price = a - b * 2 * q
assert price == 4 and q * (price - c) == 9

ALT = ("A graph with q_1 across and q_2 up, both from 0 to 9. An ink line runs from (0, 9) to (4.5, 0): the best "
       "response of firm 1. An accent line runs from (9, 0) to (0, 4.5): the best response of firm 2. They cross "
       "at the marked point (3, 3).")


@figure("c21-sgam-cournot", size=(3.2, 2.6), alt=ALT)
def cournot(p):
    p.axes(0, 9.4, 0, 9.4, xlabel="q_1", ylabel="q_2", xticks=(3, 4.5, 9), yticks=(3, 4.5, 9),
           xticklabels=("3", "4.5", "9"), yticklabels=("3", "4.5", "9"), over=0.4)
    p.segment((0, 9), (4.5, 0), color="ink", width=1.2)
    p.segment((9, 0), (0, 4.5), color="accent", width=1.2)
    p.helper((3, 0), (3, 3))
    p.helper((0, 3), (3, 3))
    p.point((3, 3), r=1.9)
    p.label((1.4, 6.5), r"\mathrm{BR}_1", pos="right", gap=3)
    p.label((6.6, 1.2), r"\mathrm{BR}_2", pos="above", color="accent", gap=3)
