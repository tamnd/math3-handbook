"""T6, Chapter 1, fig:tcoh-shift. The two short exact sequences of dimension shifting.

The augmentation sequence 0 -> I_G -> Z[G] -> Z -> 0 moves a degree up, and the norm sequence 0 -> Z -> Z[G] -> J_G -> 0
moves a degree down. The program checks both for G = C_4 with matrices: the composites are 0, and the ranks add up.
"""

from mhb.figlib import FULL, figure, tint

n = 4
# Z[G] has the basis e_0, ..., e_{n-1}. I_G has the basis e_g - e_0 for g != 0; J_G = Z[G]/Z N has the classes of
# e_1, ..., e_{n-1} as a basis, with e_0 = -(e_1 + ... + e_{n-1}).
incl = [[(1 if i == g else 0) - (1 if i == 0 else 0) for g in range(1, n)] for i in range(n)]   # n x (n-1)
aug = [[1] * n]                                                                                   # 1 x n
norm = [[1] for _ in range(n)]                                                                    # n x 1
proj = [[(1 if i == g else 0) - (1 if g == 0 else 0) for g in range(n)] for i in range(1, n)]    # (n-1) x n


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


assert mul(aug, incl) == [[0] * (n - 1)] and mul(proj, norm) == [[0]] * (n - 1)
assert len(incl[0]) + len(aug) == n and len(norm[0]) + len(proj) == n

ROWS = [(["0", "I_G", r"\mathbb{Z}[G]", r"\mathbb{Z}", "0"], [r"\iota", r"\varepsilon"],
         r"\widehat{H}^{q}(G, M) \cong \widehat{H}^{q+1}(G, I_G \otimes M)"),
        (["0", r"\mathbb{Z}", r"\mathbb{Z}[G]", "J_G", "0"], [r"N_G", r"\pi"],
         r"\widehat{H}^{q}(G, J_G \otimes M) \cong \widehat{H}^{q+1}(G, M)")]
XS = [0.3, 1.7, 3.5, 5.3, 6.6]
HALF = [0.15, 0.3, 0.55, 0.3, 0.15]
YS = [1.2, -0.7]

ALT = ("Two rows. The first row is the exact sequence 0, I_G, Z[G], Z, 0, and on its right: the Tate group of M in degree "
       "q is the Tate group of I_G tensor M in degree q + 1. The second row is 0, Z, Z[G], J_G, 0, and on its right: "
       "the Tate group of J_G tensor M in degree q is the Tate group of M in degree q + 1. The two copies of Z[G] sit "
       "in shaded boxes.")


@figure("t6-tcoh-shift", size=(FULL, 1.3), alt=ALT)
def plot(c):
    c.view(0.0, 13.5, -1.45, 1.85)
    for (terms, maps, shift), y in zip(ROWS, YS):
        c.rounded_rect(XS[2] - 0.75, y - 0.38, XS[2] + 0.75, y + 0.38, 0.1, color="accent", width=0.6,
                       fill=tint("accent", 0.75))
        for x, t in zip(XS, terms):
            c.label((x, y), t, pos="center", size="small", gap=0)
        for i in range(4):
            a, b = XS[i] + HALF[i] + 0.15, XS[i + 1] - HALF[i + 1] - 0.15
            if i == 1:
                b = XS[2] - 0.85
            if i == 2:
                a = XS[2] + 0.85
            c.arrow((a, y), (b, y), color="ink", width=0.7)
            if i in (1, 2):
                c.label(((a + b) / 2, y + 0.32), maps[i - 1], pos="center", size="scriptsize", gap=0)
        c.label((7.4, y), shift, pos="right", size="footnotesize", gap=0)
