"""F10, Chapter 3, fig:shfs-exponential-map. Two arcs of the circle with a logarithm of z on each.

U_1 is the circle without -1 and U_2 the circle without 1. On U_1 the logarithm L_1(z) = i t with t in (-pi, pi), and
on U_2 it is L_2(z) = i t with t in (0, 2 pi). The program checks at sample points that exp(L_k(z)) = z on U_k, that
L_2 = L_1 on the upper half of the overlap, and that L_2 - L_1 = 2 pi i on the lower half. So the two logarithms
do not glue, and z has no logarithm on the whole circle.
"""

import numpy as np

from mhb.figlib import figure


def L1(z):
    return 1j * np.angle(z)                         # t in (-pi, pi]


def L2(z):
    return 1j * np.mod(np.angle(z), 2 * np.pi)      # t in [0, 2 pi)


T1 = np.linspace(-np.pi, np.pi, 721)[1:-1]
T2 = np.linspace(0, 2 * np.pi, 721)[1:-1]
Z1, Z2 = np.exp(1j * T1), np.exp(1j * T2)
assert np.max(np.abs(np.exp(L1(Z1)) - Z1)) < 1e-12 and np.max(np.abs(L1(Z1) - 1j * T1)) < 1e-9
assert np.max(np.abs(np.exp(L2(Z2)) - Z2)) < 1e-12 and np.max(np.abs(L2(Z2) - 1j * T2)) < 1e-9
UP = np.exp(1j * np.linspace(0, np.pi, 361)[1:-1])
DOWN = np.exp(1j * np.linspace(-np.pi, 0, 361)[1:-1])
assert np.max(np.abs(L2(UP) - L1(UP))) < 1e-12
assert np.max(np.abs(L2(DOWN) - L1(DOWN) - 2j * np.pi)) < 1e-12

ALT = ("A circle with the points 1 on the right and minus 1 on the left marked as hollow dots. Outside the circle a "
       "colored arc U 1 runs all the way round except at minus 1; inside it a second arc U 2 runs round except at "
       "1. The point 1 is in the gap of the inner arc and minus 1 in the gap of the outer one. Above the circle the words they agree; below it, they differ by 2 pi i.")

R, R1, R2, GAP = 1.0, 1.22, 0.78, 16.0


@figure("f10-shfs-exponential-map", size=(3.2, 2.4), alt=ALT)
def exponential_map(c):
    c.circle((0, 0), R, color="muted", width=0.6)
    c.arc((0, 0), R1, -180 + GAP, 180 - GAP, color="series1", width=1.4)
    c.arc((0, 0), R2, GAP, 360 - GAP, color="series2", width=1.4)
    c.point((R, 0), "1", pos="left", hollow=True, gap=3.0)
    c.point((-R, 0), "-1", pos="left", hollow=True, gap=3.0)
    c.label((R1 * np.cos(np.radians(35)), R1 * np.sin(np.radians(35))), "U_1", pos=35, color="series1",
            size="footnotesize")
    c.label((R2 * np.cos(np.radians(215)), R2 * np.sin(np.radians(215))), "U_2", pos=35, color="series2",
            size="footnotesize")
    c.text((0, R1 + 0.12), "they agree", pos="above", size="footnotesize")
    c.text((0, -R1 - 0.12), r"they differ by $2 \pi i$", pos="below", size="footnotesize")
