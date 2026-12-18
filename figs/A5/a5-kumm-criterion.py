"""A5, Chapter 8, fig:kumm-criterion. The two directions of Galois's criterion.

Left: a radical tower K <= K(zeta) = F_0 <= F_1 <= ... <= F_t = M. Right: the chain G >= H_0 >= H_1 >= ... >= H_t = 1
with H_i = Gal(M/F_i). The fundamental theorem matches each field with a subgroup. The upper arrow reads the tower as a
chain with abelian quotients; the lower arrow reads a chain with quotients of prime order as a tower of Kummer steps.
The program checks the pattern on the example x^5 - 2, where t = 1: the degrees 4, 5 of the tower equal the indices
of F_20 >= T >= 1.
"""

from mhb.figlib import figure

DEG = [4, 5]
ORDERS = [20, 5, 1]
assert [ORDERS[i] // ORDERS[i + 1] for i in range(2)] == DEG

ALT = ("Two columns joined by double arrows at each level. Left, the fields from the bottom: K, K of zeta = F 0, F 1, "
       "dots, F t = M; the first step is marked roots of unity, the others Kummer steps. Right, the groups from the "
       "bottom: G, H 0, H 1, dots, H t = 1; the first quotient is marked abelian, the others cyclic. Above, an arrow "
       "from left to right says radicals give a solvable group. Below, an arrow from right to left says a solvable "
       "group gives radicals.")

FIELDS = [r"K", r"K(\zeta) = F_0", r"F_1", r"\vdots", r"F_t = M"]
GROUPS = [r"G", r"H_0", r"H_1", r"\vdots", r"H_t = 1"]
LEFT = [r"\text{roots of unity}", r"\text{Kummer step}", "", ""]
RIGHT = [r"\text{abelian}", r"\text{cyclic}", "", ""]


@figure("a5-kumm-criterion", size=(5.0, 2.9), alt=ALT)
def criterion(c):
    xf, xg = -1.1, 1.1
    for k in range(5):
        c.label((xf, k), FIELDS[k], pos="center", size="footnotesize")
        c.label((xg, k), GROUPS[k], pos="center", size="footnotesize")
        if k != 3:
            c.arrow((xf + 0.75, k), (xg - 0.5, k), color="muted", width=0.4, both=True)
    for k in range(4):
        if k in (2, 3):
            continue
        for x in (xf, xg):
            c.segment((x, k + 0.22), (x, k + 0.78), color="accent", width=0.6)
        c.label((xf, k + 0.5), LEFT[k], pos="left", size="scriptsize", color="accent", gap=4)
        c.label((xg, k + 0.5), RIGHT[k], pos="right", size="scriptsize", color="accent", gap=4)
    for x in (xf, xg):
        c.segment((x, 2.22), (x, 2.6), color="accent", width=0.6)
        c.segment((x, 3.4), (x, 3.78), color="accent", width=0.6)
    c.arrow((-1.0, 4.65), (1.0, 4.65), color="ink", width=0.6)
    c.text((0, 4.65), "radicals give a solvable group", pos="above", size="scriptsize")
    c.arrow((1.0, -0.65), (-1.0, -0.65), color="ink", width=0.6)
    c.text((0, -0.65), "a solvable group gives radicals", pos="below", size="scriptsize")
