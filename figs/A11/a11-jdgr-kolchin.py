"""A11, Chapter 3, fig:jdgr-kolchin. The flag ke_1 in ke_1 + ke_2 in k^3 fixed by U_3, drawn over the real numbers.

The program builds u = 1 + a E_12 + b E_23 + c E_13 with a = 0.6, b = 0.7, c = 0.5 and computes u e_1, u e_2 and
u e_3. It checks that u e_1 = e_1, that u e_2 - e_2 lies in V_1 = k e_1 (its last two coordinates are 0) and that
u e_3 - e_3 lies in V_2 = k e_1 + k e_2 (its last coordinate is 0). These are the three facts of the caption.
"""

from mhb.figlib import FULL, figure

A, B, C = 0.6, 0.7, 0.5
U = [[1.0, A, C], [0.0, 1.0, B], [0.0, 0.0, 1.0]]


def apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) for i in range(3))


E1, E2, E3 = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)
UE1, UE2, UE3 = apply(U, E1), apply(U, E2), apply(U, E3)
assert UE1 == E1
d2 = [x - y for x, y in zip(UE2, E2)]
assert d2[1] == 0 and d2[2] == 0 and d2[0] == A
d3 = [x - y for x, y in zip(UE3, E3)]
assert d3[2] == 0 and (d3[0], d3[1]) == (C, B)

ALT = ("A picture of space. A shaded square in the horizontal plane is V_2, the span of e_1 and e_2; a thick "
       "coloured line along the e_1 direction is V_1. Black arrows show e_1, e_2 and e_3 from the origin. Coloured "
       "arrows show u e_2, which is e_2 moved along e_1 and stays in the plane, and u e_3, which is e_3 moved "
       "parallel to the plane. Dashed lines join e_2 to u e_2 and e_3 to u e_3.")


@figure("a11-jdgr-kolchin", size=(FULL * 0.6, 2.4), alt=ALT)
def kolchin(c):
    c.polygon3([(0, 0, 0), (1.5, 0, 0), (1.5, 1.5, 0), (0, 1.5, 0)], fill="accent", k=0.88, opacity=0.8)
    c.segment3((0, 0, 0), (1.7, 0, 0), color="accent", width=1.6)
    c.arrow3((0, 0, 0), E1, width=0.9)
    c.arrow3((0, 0, 0), E2, width=0.9)
    c.arrow3((0, 0, 0), E3, width=0.9)
    c.arrow3((0, 0, 0), UE2, color="accent", width=0.9)
    c.arrow3((0, 0, 0), UE3, color="accent", width=0.9)
    c.segment3(E2, UE2, color="muted", width=0.5, dash="dashed")
    c.segment3(E3, UE3, color="muted", width=0.5, dash="dashed")
    c.label(E1, "e_1", pos="below", gap=4)
    c.label(E2, "e_2", pos="above", gap=5)
    c.label(E3, "e_3", pos="left", gap=4)
    c.label(UE2, "ue_2", pos="above right", gap=3, color="accent")
    c.label(UE3, "ue_3", pos="right", gap=4, color="accent")
    c.label((1.7, 0, 0), "V_1", pos="below", gap=4, color="accent")
    c.label((1.5, 1.5, 0), "V_2", pos="right", gap=4, color="accent")
