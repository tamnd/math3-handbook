"""P4, Chapter 2, fig:cmc-cyclic. A chain with the period 3 and its cyclic classes.

The chain on {0, ..., 5} moves from C_0 = {0, 1} to C_1 = {2, 3}, from C_1 to C_2 = {4, 5} and from C_2 back to C_0:
P(0, 2) = P(0, 3) = 1/2, P(1, 2) = 1, P(2, 4) = 1/3, P(2, 5) = 2/3, P(3, 4) = 1, P(4, 0) = P(4, 1) = 1/2, P(5, 0) = 1.
Panel (a) draws the graph, panel (b) the values P^n(0, 0) for n = 0, ..., 36 and their running means. The program
checks pi = (10, 4, 9, 5, 8, 6)/42 exactly, that P^n(0, 0) = 0 unless 3 divides n, that P^36(0, 0) is within 10^-3 of
3 pi(0) = 5/7, and that the running mean at n = 36 is within 0.03 of pi(0) = 5/21.
"""

import math
from fractions import Fraction as Fr

import numpy as np

from _cmc import bend, node
from mhb.figlib import FULL, figure

EDGES = {(0, 2): Fr(1, 2), (0, 3): Fr(1, 2), (1, 2): Fr(1), (2, 4): Fr(1, 3), (2, 5): Fr(2, 3), (3, 4): Fr(1),
         (4, 0): Fr(1, 2), (4, 1): Fr(1, 2), (5, 0): Fr(1)}
PM = [[EDGES.get((i, j), Fr(0)) for j in range(6)] for i in range(6)]
assert all(sum(r) == 1 for r in PM)
PI = [Fr(v, 42) for v in (10, 4, 9, 5, 8, 6)]
assert sum(PI) == 1 and all(sum(PI[i] * PM[i][j] for i in range(6)) == PI[j] for j in range(6))
N = 36
A = np.array(PM, dtype=float)
ROW, Q = [], np.eye(6)
for n in range(N + 1):
    ROW.append(Q[0, 0])
    Q = Q @ A
assert all(ROW[n] == 0 for n in range(N + 1) if n % 3)
assert abs(ROW[N] - 5 / 7) < 1e-3
MEAN = np.cumsum(ROW) / np.arange(1, N + 2)
assert abs(MEAN[N] - 5 / 21) < 0.03

if __name__ == "__main__":
    print(f"P^36(0, 0) = {ROW[N]:.5f}, 5/7 = {5 / 7:.5f}, mean {MEAN[N]:.4f}, 5/21 = {5 / 21:.4f}")

ALT = ("Two panels. (a) Six circles in three pairs at the corners of a triangle, labelled C_0 with 0 and 1, C_1 with "
       "2 and 3, and C_2 with 4 and 5. Arrows go only from C_0 to C_1, from C_1 to C_2 and from C_2 to C_0. (b) Dots "
       "for P^n(0, 0) against n from 0 to 36: zero unless n is a multiple of 3, and on the multiples of 3 they "
       "approach the dashed level 5/7. A curve of running means approaches the lower level 5/21.")


@figure("p4-cmc-cyclic", size=(FULL, 2.4), panels=2, ratios=(1, 1.4), share=False, aspect="equal", alt=ALT)
def cyclic(a, b):
    a.view(-2.2, 2.2, -1.9, 2.1)
    pos = {}
    for r, ang in enumerate((90, -30, 210)):
        t = math.radians(ang)
        cx, cy = 1.35 * math.cos(t), 1.35 * math.sin(t)
        tx, ty = -math.sin(t), math.cos(t)
        sgn = 1 if r == 0 else -1
        pos[2 * r] = (cx - sgn * 0.38 * tx, cy - sgn * 0.38 * ty)
        pos[2 * r + 1] = (cx + sgn * 0.38 * tx, cy + sgn * 0.38 * ty)
        a.label((1.95 * math.cos(t), 1.95 * math.sin(t)), f"C_{r}", pos="center", size="footnotesize")
    for k, p in pos.items():
        node(a, p, f"{k}", r=0.2, color=("series1", "series2", "series3")[k // 2])
    for (i, j) in EDGES:
        bend(a, pos[i], pos[j], r=0.2, k=0.06)
    a.caption = r"the classes $C_0$, $C_1$, $C_2$"
    sx, sy = 4 / N, 2.5
    b.view(-0.5, 4.5, -0.4, 2.8)
    b.axes(0, 4, 0, sy, xlabel="n", ylabel="", xticks=[0, 12 * sx, 24 * sx, 4], xticklabels=["0", "12", "24", "36"],
           yticks=[0, sy / 2, sy], yticklabels=["0", "0.5", "1"], over=0.15, origin=(0, 0), zero="")
    b.path([(0, sy * 5 / 7), (4, sy * 5 / 7)], color="muted", width=0.5, dash="dashed")
    b.path([(0, sy * 5 / 21), (4, sy * 5 / 21)], color="muted", width=0.5, dash="dotted")
    for n in range(N + 1):
        b.point((n * sx, sy * ROW[n]), color="series1", r=1.3)
    b.curve([(n * sx, sy * float(MEAN[n])) for n in range(N + 1)], color="series2", width=0.8)
    b.label((4, sy * 5 / 7), r"3\pi(0)", pos="above left", size="footnotesize")
    b.label((4, sy * 5 / 21), r"\pi(0)", pos="above left", size="footnotesize")
    b.caption = r"$P^n(0, 0)$ and its running mean"
