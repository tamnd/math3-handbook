"""D15, Chapter 8, fig:alll-shearer. Shearer's number q_empty with all p_i = p for the triangle, the path with three
vertices and the cycle C_4.

The program computes q_empty from its definition as a sum over the independent sets, with fractions, and checks
the forms 1 - 3p, 1 - 3p + p^2 and 1 - 4p + 2p^2 at many points, the values 7/10, 71/100 and 62/100 at p = 1/10,
the zeros 1/3, (3 - sqrt 5)/2 and 1 - 1/sqrt 2, and the values 1/(3e) and 4/27 of the dotted lines.
"""

import math
from fractions import Fraction
from itertools import combinations

from mhb.figlib import FULL, figure, style


def q_empty(n, edges, p):
    total = Fraction(0)
    for size in range(n + 1):
        for s in combinations(range(n), size):
            if all((a, b) not in edges and (b, a) not in edges for a, b in combinations(s, 2)):
                total += (-1) ** size * p ** size
    return total


K3 = {(0, 1), (1, 2), (0, 2)}
P3 = {(0, 1), (1, 2)}
C4 = {(0, 1), (1, 2), (2, 3), (3, 0)}
for j in range(0, 101):
    p = Fraction(j, 200)
    assert q_empty(3, K3, p) == 1 - 3 * p
    assert q_empty(3, P3, p) == 1 - 3 * p + p * p
    assert q_empty(4, C4, p) == 1 - 4 * p + 2 * p * p
t = Fraction(1, 10)
assert (q_empty(3, K3, t), q_empty(3, P3, t), q_empty(4, C4, t)) == (Fraction(7, 10), Fraction(71, 100),
                                                                     Fraction(62, 100))
Z = [1 / 3, (3 - math.sqrt(5)) / 2, 1 - 1 / math.sqrt(2)]
assert abs(1 - 3 * Z[1] + Z[1] ** 2) < 1e-12 and abs(1 - 4 * Z[2] + 2 * Z[2] ** 2) < 1e-12
assert [round(z, 3) for z in Z] == [0.333, 0.382, 0.293]
E3 = 1 / (3 * math.e)
assert round(E3, 4) == 0.1226 and round(4 / 27, 4) == 0.1481

ALT = ("A plot against p from 0 to 0.45, with the vertical axis from -0.4 to 1. Three falling curves, labelled K3, "
       "P3 and C4, start at 1 for p = 0. The solid straight line 1 - 3p crosses zero at one third. The dashed curve 1 - 3p + p squared "
       "crosses zero at 0.382, and the dash-dot curve 1 - 4p + 2p squared crosses zero first, at 0.293. Two dotted "
       "vertical lines stand at 0.123 and 0.148, where all three curves are still well above zero.")

P1 = 0.45


@figure("d15-alll-shearer", size=(0.8 * FULL, 2.5), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, P1 + 0.01, -0.42, 1.05, xlabel="p", ylabel="q_\\emptyset", xticks=[0.1, 0.2, 0.3, 0.4],
           yticks=[-0.2, 0.5, 1], over=0.02, zero="0")
    for x in (E3, 4 / 27):
        c.segment((x, -0.4), (x, 1.0), color="muted", width=style.CTRL, dash="dotted")
    c.function(lambda p: 1 - 3 * p, 0, P1, color="series1", width=style.CURVE)
    c.function(lambda p: 1 - 3 * p + p * p, 0, P1, color="series2", width=style.CURVE, dash="dashed")
    c.function(lambda p: 1 - 4 * p + 2 * p * p, 0, P1, color="series3", width=style.CURVE, dash="dash dot")
    for z in Z:
        c.point((z, 0), r=1.8)
    c.label((0.40, 1 - 3 * 0.40), "K_3", pos="below left", size="footnotesize", color="series1", gap=3.0)
    c.label((0.42, 1 - 3 * 0.42 + 0.42 ** 2), "P_3", pos="above right", size="footnotesize", color="series2",
            gap=3.0)
    c.label((0.44, 1 - 4 * 0.44 + 2 * 0.44 ** 2), "C_4", pos="below left", size="footnotesize", color="series3",
            gap=3.0)
