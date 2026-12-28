"""A15, Chapter 7, fig:gfit-radical. The four layers 1 <= R <= S <= K <= G of a finite group.

The program finds the orders of the layers for GL_2(5) wr Z/2 from the orders of GL_2(5), SL_2(5) and the scalar matrices."""

from itertools import product

from mhb.figlib import WIDE, figure, tint

GL = [m for m in product(range(5), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 5]
SL = [m for m in GL if (m[0] * m[3] - m[1] * m[2]) % 5 == 1]
SCALAR = [m for m in GL if m[0] == m[3] and m[1] == m[2] == 0]
SIMPLE = len(SL) // len([m for m in SCALAR if m in SL])
LAYER = [len(SCALAR) ** 2, SIMPLE ** 2, (len(GL) // (len(SCALAR) * SIMPLE)) ** 2, 2]
assert LAYER == [16, 3600, 4, 2]
assert LAYER[0] * LAYER[1] * LAYER[2] * LAYER[3] == len(GL) ** 2 * 2 == 460800

EDGES = ["1", "R", "S", "K", "G"]
INSIDE = ["R = R(G)", r"S/R \cong T_1 \times \dots \times T_k",
          r"K/S \le \operatorname{Out}(T_1) \times \dots \times \operatorname{Out}(T_k)", r"G/K \le S_k"]
H = [0, 0.8, 1.6, 2.4, 3.2]
ALT = ("Four layers of equal height on top of each other. The five horizontal edges have the labels 1, R, S, K and G from bottom "
       "to top. In the layers are, from below, the solvable radical R = R(G), then S/R isomorphic to the product of T1 to Tk, then K/S in the "
       "product of the groups Out(T1) to Out(Tk), then G/K in the symmetric group of degree k. The second layer is shaded. On "
       "the right are the numbers 16, 3600, 4 and 2 from below.")


@figure("a15-gfit-radical", size=(WIDE, 2.7), alt=ALT)
def radical(c):
    for k in range(4):
        c.path([(0, H[k]), (4.6, H[k]), (4.6, H[k + 1]), (0, H[k + 1])], closed=True, width=0.9,
               fill=tint("accent", 0.8) if k == 1 else None)
        c.label((2.3, (H[k] + H[k + 1]) / 2), INSIDE[k], pos="center")
        c.label((5.0, (H[k] + H[k + 1]) / 2), str(LAYER[k]), pos="right", color="accent")
    for y, n in zip(H, EDGES):
        c.label((0, y), n, pos="left", gap=4)
