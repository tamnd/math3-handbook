"""C21, Chapter 7, fig:rpgm-phases. The phases of the strategy profile in part 2 of the folk theorem of Fudenberg and
Maskin.

In the phase A the device draws a pure profile with a lottery of mean v. If player i deviates alone, the players play
the minmax profile m^i for L periods (the phase B_i) and then the lottery with mean x^i (the phase C_i). A deviation of
player i in C_i starts B_i again, and a deviation of another player k in B_i or in C_i starts B_k. The program checks
the numbers of a small case: with v = (2, 2) in the prisoner's dilemma, rho = 1/2, w = (1, 1) and the bound
M_i = 5, the cube of radius rho about v lies in the feasible set V, v_i - rho > w_i, the points x^1 = (3/2, 7/4) and
x^2 = (7/4, 3/2) satisfy x^j_i - x^i_i = rho/2 for i != j, and L = 11 is the least integer with L (x^i_i - w_i) > M_i.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure

v, rho, w, M = (Fr(2), Fr(2)), Fr(1, 2), (Fr(1), Fr(1)), Fr(5)


def in_V(y):
    """V is the quadrilateral with the sides x + 4y = 5, 3x + 2y = 15, 2x + 3y = 15 and 4x + y = 5."""
    a, b = y
    return a + 4 * b >= 5 and 3 * a + 2 * b <= 15 and 2 * a + 3 * b <= 15 and 4 * a + b >= 5


assert all(in_V((v[0] + s * rho, v[1] + t * rho)) for s in (-1, 1) for t in (-1, 1))
assert all(v[i] - rho > w[i] for i in range(2))
x = {j: tuple(v[i] - (rho if i == j else rho / 2) for i in range(2)) for j in range(2)}
assert x[0] == (Fr(3, 2), Fr(7, 4)) and x[1] == (Fr(7, 4), Fr(3, 2))
assert all(x[j][i] - x[i][i] == rho / 2 for i in range(2) for j in range(2) if i != j)
L = next(n for n in range(1, 100) if all(n * (x[i][i] - w[i]) > M for i in range(2)))
assert L == 11

HW, HH = 0.55, 0.3
BOX = {"A": (0.0, 1.3), "B_i": (2.6, 1.3), "C_i": (5.2, 1.3), "B_k": (3.9, 0.0)}
INSIDE = {"A": r"A\colon v", "B_i": r"B_i\colon m^i", "C_i": r"C_i\colon x^i", "B_k": r"B_k\colon m^k"}
ALT = ("Four rounded boxes. In the top row: A with v, B_i with m^i, and C_i with x^i. An arrow labeled i deviates goes "
       "from A to B_i, an arrow labeled after L periods goes from B_i to C_i, and a curved arrow labeled i deviates "
       "goes from C_i back to B_i. Below, between B_i and C_i, is the box B_k with m^k, and dashed arrows labeled k "
       "deviates go down to it from B_i and from C_i.")


@figure("c21-rpgm-phases", size=(4.4, 1.9), alt=ALT)
def phases(p):
    p.view(-0.8, 6.0, -0.55, 2.35)
    for name, (cx, cy) in BOX.items():
        p.rounded_rect(cx - HW, cy - HH, cx + HW, cy + HH, 0.12, color="accent" if name == "A" else "ink",
                       width=0.9)
        p.label((cx, cy), INSIDE[name], pos="center")
    (ax, ay), (bx, by), (cx, cy), (kx, ky) = BOX["A"], BOX["B_i"], BOX["C_i"], BOX["B_k"]
    p.arrow((ax + HW + 0.04, ay), (bx - HW - 0.06, by), width=0.8)
    p.text(((ax + bx) / 2, ay + 0.03), r"$i$ deviates", pos="above", size="footnotesize")
    p.arrow((bx + HW + 0.04, by), (cx - HW - 0.06, cy), width=0.8)
    p.text(((bx + cx) / 2, by - 0.03), r"after $L$ periods", pos="below", size="footnotesize")
    p.path([(cx - 0.2, cy + HH + 0.03), (cx - 0.5, cy + HH + 0.45), (bx + 0.5, by + HH + 0.45),
            (bx + 0.2, by + HH + 0.05)], color="ink", width=0.8, arrow="->", smooth=True)
    p.text(((bx + cx) / 2, by + HH + 0.47), r"$i$ deviates", pos="above", size="footnotesize")
    p.arrow((bx + 0.15, by - HH - 0.03), (kx - 0.3, ky + HH + 0.05), width=0.8, dash="dashed")
    p.arrow((cx - 0.15, cy - HH - 0.03), (kx + 0.3, ky + HH + 0.05), width=0.8, dash="dashed")
    p.text((kx + HW + 0.1, ky), r"$k$ deviates", pos="right", size="footnotesize")
