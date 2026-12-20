"""A6, Chapter 12, fig:jrad-pims. The principal indecomposable modules P_1 = T_2(k)E_11 and P_2 = T_2(k)E_22 of T_2(k).

The program works over F_2 and F_3 as test fields. It checks that T_2(k)E_11 = kE_11, the first column, and that
T_2(k)E_22 = kE_12 + kE_22, the second column. The radical J = kE_12 gives JP_1 = 0 and JP_2 = kE_12. It checks that
E_11 acts as 1 on E_11 and E_12 (so they span copies of S_1) and that E_22 acts as 1 on E_22 modulo JP_2 (the top S_2),
and that left multiplication by E_12 sends E_22 to E_12.
"""

from itertools import product

from mhb.figlib import FULL, figure


def mul(a, b, p):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) % p for j in range(2)) for i in range(2))


def mat(x11=0, x12=0, x22=0):
    return ((x11, x12), (0, x22))


E11, E12, E22 = mat(1), mat(0, 1), mat(0, 0, 1)
for p in (2, 3):
    T = [mat(a, b, d) for a, b, d in product(range(p), repeat=3)]
    J = {mat(0, b) for b in range(p)}
    assert {mul(t, E11, p) for t in T} == {mat(a) for a in range(p)}
    assert {mul(t, E22, p) for t in T} == {mat(0, b, d) for b, d in product(range(p), repeat=2)}
    assert {mul(j, mat(a), p) for j in J for a in range(p)} == {mat()}
    assert {mul(j, mat(0, b, d), p) for j in J for b, d in product(range(p), repeat=2)} == J
assert mul(E11, E11, 2) == E11 and mul(E11, E12, 2) == E12 and mul(E22, E12, 2) == mat()
assert mul(E22, E22, 2) == E22 and mul(E11, E22, 2) == mat() and mul(E12, E22, 2) == E12

ALT = ("Left: one box labelled k E 1 1, a copy of S 1, for P 1, the first column. Right: for P 2, the second column, a "
       "top box labelled k E 2 2, a copy of S 2, above a box in the accent colour labelled k E 1 2, a copy of S 1. An "
       "arrow labelled E 1 2 times goes from the top box down to the lower box.")

BW, BH = 1.3, 0.42


def box(c, x, y, text, col):
    c.region([(x, y), (x + BW, y), (x + BW, y - BH), (x, y - BH)], color=col, k=0.8 if col == "accent" else 0.9,
             edge=col)
    c.label((x + BW / 2, y - BH / 2), text, pos="center", size="footnotesize")


@figure("a6-jrad-pims", size=(FULL, 1.9), alt=ALT)
def pims(c):
    box(c, 0, -0.45, r"kE_{11} \cong S_1", "accent")
    c.label((BW / 2, 0.25), r"P_1 = T_2(k)E_{11}", pos="center", size="footnotesize")
    x2 = BW + 1.6
    box(c, x2, 0, r"kE_{22} \cong S_2", "ink")
    box(c, x2, -0.9, r"kE_{12} \cong S_1", "accent")
    c.arrow((x2 + BW / 2, -BH - 0.03), (x2 + BW / 2, -0.87), color="muted", width=0.6, label=r"E_{12} \cdot",
            pos="right", at=0.5)
    c.label((x2 + BW / 2, 0.25), r"P_2 = T_2(k)E_{22}", pos="center", size="footnotesize")
    c.label((x2 + BW + 0.2, -BH / 2), r"\text{top } P_2/JP_2", pos="right", size="scriptsize", color="muted")
    c.label((x2 + BW + 0.2, -0.9 - BH / 2), r"JP_2", pos="right", size="scriptsize", color="muted")
