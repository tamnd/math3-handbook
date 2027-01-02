"""T6, Chapter 1, fig:tcoh-complete. The complete resolution of Z over Z[G] and its Tate complex.

The top row is the complete resolution X: the resolution P, then its dual P^*, joined through Z. The bottom row is
Hom_G(X, M), where the terms of negative degree are P_i (x) M over G and the joint becomes the norm N_G. The program
checks for G = C_3 that the composite of the augmentation and its dual is the norm element, as a matrix on Z[G].
"""

from mhb.figlib import FULL, figure

# The check: for G = C_3 with the basis e_0, e_1, e_2 of P_0 = Z[G], the augmentation sends each e_g to 1, and its dual
# sends 1 to e_0^* + e_1^* + e_2^*. Under e_g^* <-> e_g the composite is the matrix of multiplication by N_G.
n = 3
eps = [1] * n                                    # a 1 x n matrix
dual = [[1] for _ in range(n)]                   # an n x 1 matrix
composite = [[dual[i][0] * eps[j] for j in range(n)] for i in range(n)]
norm = [[sum(1 for g in range(n) if (g + j) % n == i) for j in range(n)] for i in range(n)]
assert composite == norm

COLS = [2.5, 7.0, 11.0, 15.5]                    # the degrees 1, 0, -1, -2
DEG = ["1", "0", "-1", "-2"]
TOP = ["P_1", "P_0", "P_0^{*}", "P_1^{*}"]
BOTTOM = [r"\operatorname{Hom}_G(P_1, M)", "M", "M", r"P_1 \otimes_G M"]
HALF_TOP = [0.45, 0.45, 0.55, 0.55]              # half widths of the top labels, in units of the view
HALF_BOTTOM = [2.0, 0.35, 0.35, 1.45]
YT, YB, YZ = 1.6, -1.4, 3.2

ALT = ("Two rows. The top row is P_1, P_0, P_0 star, P_1 star with arrows to the right, in the degrees 1, 0, -1, -2. "
       "Above the middle arrow sits Z, with the arrow epsilon from P_0 to Z and the arrow epsilon star from Z to P_0 "
       "star. The bottom row is Hom_G(P_1, M), M, M, P_1 tensor M with arrows to the left, and the arrow between "
       "the two copies of M is the norm N_G.")


@figure("t6-tcoh-complete", size=(FULL, 1.75), alt=ALT)
def plot(c):
    c.view(-1.2, 19.2, -2.7, 3.9)
    for x, t, d in zip(COLS, TOP, DEG):
        c.label((x, YT), t, pos="center", size="small", gap=0)
        c.label((x, YT - 0.8), d, pos="center", size="scriptsize", color="muted", gap=0)
    for x, t, d in zip(COLS, BOTTOM, DEG):
        c.label((x, YB), t, pos="center", size="small", gap=0)
        c.label((x, YB - 0.8), d, pos="center", size="scriptsize", color="muted", gap=0)
    c.label((-0.4, YT), r"\cdots", pos="center", size="small", gap=0)
    c.label((18.4, YT), r"\cdots", pos="center", size="small", gap=0)
    c.arrow((0.1, YT), (COLS[0] - HALF_TOP[0] - 0.2, YT), color="ink", width=0.8)
    c.arrow((COLS[3] + HALF_TOP[3] + 0.2, YT), (17.9, YT), color="ink", width=0.8)
    for i in range(3):
        a, b = COLS[i] + HALF_TOP[i] + 0.25, COLS[i + 1] - HALF_TOP[i + 1] - 0.25
        c.arrow((a, YT), (b, YT), color="accent" if i == 1 else "ink", width=0.8)
        p, q = COLS[i + 1] - HALF_BOTTOM[i + 1] - 0.25, COLS[i] + HALF_BOTTOM[i] + 0.25
        c.arrow((p, YB), (q, YB), color="accent" if i == 1 else "ink", width=0.8)
    xm = (COLS[1] + COLS[2]) / 2
    c.label((xm, YZ), r"\mathbb{Z}", pos="center", size="small", gap=0)
    c.arrow((COLS[1] + 0.4, YT + 0.4), (xm - 0.4, YZ - 0.25), color="accent", width=0.8)
    c.arrow((xm + 0.4, YZ - 0.25), (COLS[2] - 0.4, YT + 0.4), color="accent", width=0.8)
    c.label((COLS[1] + 0.9, YZ - 0.1), r"\varepsilon", pos="center", size="footnotesize", color="accent", gap=0)
    c.label((COLS[2] - 0.9, YZ - 0.1), r"\varepsilon^{*}", pos="center", size="footnotesize", color="accent",
            gap=0)
    c.label((xm, YT - 0.45), r"\partial_0", pos="center", size="scriptsize", color="accent", gap=0)
    c.label((xm, YB + 0.45), r"N_G", pos="center", size="footnotesize", color="accent", gap=0)
