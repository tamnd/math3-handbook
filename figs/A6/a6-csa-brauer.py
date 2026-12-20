"""A6, Chapter 13, fig:csa-brauer. The central simple algebras over R in two rows, the classes [R] and [H].

Row [R]: R, M_2(R), M_3(R), M_4(R) with dimensions 1, 4, 9, 16. Row [H]: H, M_2(H), M_3(H) with dimensions 4, 16,
36. An arrow from H in the lower row to M_4(R) in the upper row is labelled H (x) H, since H (x)_R H = M_4(R). The
program models M_n(D) by (n, d) with d = 1 for R and 2 for H, checks the dimensions n^2 d^2, and checks that
H (x) H has the dimension 16 of M_4(R) and lands in the class [R].
"""

from mhb.figlib import FULL, figure

ROWS = {1: [(n, 1) for n in (1, 2, 3, 4)], 2: [(n, 2) for n in (1, 2, 3)]}


def dim(alg):
    n, d = alg
    return n * n * d * d


assert [dim(a) for a in ROWS[1]] == [1, 4, 9, 16]
assert [dim(a) for a in ROWS[2]] == [4, 16, 36]
HH = (4, 1)                                    # H (x) H = M_4(R)
assert dim(HH) == dim((1, 2)) ** 2 and HH in ROWS[1]

NAME = {1: r"\mathbb{R}", 2: r"\mathbb{H}"}

ALT = ("Two rows of dots. The upper row, labelled [R], holds R, M 2 of R, M 3 of R and M 4 of R, with dimensions 1, "
       "4, 9 and 16. The lower row, labelled [H] in the accent colour, holds H, M 2 of H and M 3 of H, with "
       "dimensions 4, 16 and 36. An arrow labelled H tensor H goes from H up to M 4 of R.")


def ring(n, d):
    return NAME[d] if n == 1 else rf"M_{n}({NAME[d]})"


@figure("a6-csa-brauer", size=(FULL, 1.7), alt=ALT)
def brauer(c):
    DX, Y = 1.5, {1: 1.0, 2: 0.0}
    for d, row in ROWS.items():
        col = "accent" if d == 2 else "ink"
        c.label((-0.9, Y[d]), rf"[{NAME[d]}]", pos="center", color=col)
        c.segment((-0.3, Y[d]), (DX * (len(row) - 1) + 0.6, Y[d]), color="light", width=0.5)
        for k, a in enumerate(row):
            c.point((DX * k, Y[d]), rf"{ring(*a)}\ ({dim(a)})", pos="above", color=col, size="footnotesize")
    c.label((DX * 4 - 0.2, Y[1]), r"\cdots", pos="center", color="muted")
    c.label((DX * 3 - 0.2, Y[2]), r"\cdots", pos="center", color="muted")
    c.arrow((0.15, Y[2] + 0.1), (DX * 3 - 0.15, Y[1] - 0.1), color="accent", label=r"\mathbb{H} \otimes \mathbb{H}",
            at=0.62, pos="below right", width=0.6)
