"""A10, Chapter 3, fig:resl-horseshoe. The horseshoe lemma.

Black: the exact row 0 -> A' -> A -> A'' -> 0 and the resolutions P' and P'' of its ends. Colored: the middle column.
Dashed: lambda and theta_1, from the right column to the left. The program checks the matrices of the example
0 -> Z/2 -> Z/4 -> Z/2 -> 0: the composite is 0 modulo 4 and the cokernel is cyclic exactly for odd theta.
"""

from math import gcd

from mhb.figlib import FULL, figure

for theta in range(-5, 6):
    first = gcd(gcd(2, theta), gcd(0, 2))
    assert 2 * 2 - 0 * theta == 4 and (first == 1) == (theta % 2 == 1)
assert all((2 * (2 * a - c) + 1 * (2 * c)) % 4 == 0 for a in range(4) for c in range(4))

ALT = ("A grid with three columns. The bottom row is 0, A prime, A, A double prime, 0. Above A prime and above A double "
       "prime stand two black columns, the resolutions P prime and P double prime. The middle column is colored, and "
       "its terms are the sums of the terms on both sides. A dashed arrow lambda goes from P double prime 0 down to A, "
       "and a dashed arrow theta 1 goes from P double prime 1 across to P prime 0.")

X = [0.0, 2.5, 5.0]
Y = [0.0, 1.15, 2.3]


@figure("a10-resl-horseshoe", size=(FULL, 3.0), alt=ALT)
def horseshoe(c):
    for x, t in zip(X, ("A'", "A", "A''")):
        c.label((x, Y[0]), t, pos="center")
    c.label((X[0] - 1.1, 0), "0", pos="center")
    c.label((X[2] + 1.1, 0), "0", pos="center")
    for p, q, n in ((X[0] - 0.95, X[0] - 0.25, None), (X[0] + 0.25, X[1] - 0.22, "i"), (X[1] + 0.22, X[2] - 0.28, "p"),
                    (X[2] + 0.28, X[2] + 0.95, None)):
        c.arrow((p, 0), (q, 0), width=0.7, label=n, pos="below", at=0.5)
    for k in (1, 2):
        n = k - 1
        c.label((X[0], Y[k]), f"P'_{n}", pos="center")
        c.label((X[1], Y[k]), rf"P'_{n} \oplus P''_{n}", pos="center", color="accent")
        c.label((X[2], Y[k]), f"P''_{n}", pos="center")
        c.arrow((X[0] + 0.3, Y[k]), (X[1] - 0.68, Y[k]), color="muted", width=0.5)
        c.arrow((X[1] + 0.68, Y[k]), (X[2] - 0.3, Y[k]), color="muted", width=0.5)
        for x, col, left, name in ((X[0], "ink", "left", (r"\varepsilon'", "d'_1")), (X[1], "accent", "left", ("", "")),
                                   (X[2], "ink", "right", (r"\varepsilon''", "d''_1"))):
            c.arrow((x, Y[k] - 0.24), (x, Y[k - 1] + 0.22), color=col, width=0.8, label=name[n] or None, pos=left,
                    at=0.5)
    for x, col in zip(X, ("ink", "accent", "ink")):
        c.arrow((x, Y[2] + 0.7), (x, Y[2] + 0.24), color=col, width=0.8)
        c.label((x, Y[2] + 0.86), r"\vdots", pos="center", color=col)
    c.arrow((X[2] - 0.27, Y[1] - 0.18), (X[1] + 0.2, Y[0] + 0.17), color="accent", width=0.9, dash="dashed",
            label=r"\lambda", pos="below right", at=0.45)
    c.arrow((X[2] - 0.3, Y[2] - 0.14), (X[0] + 0.3, Y[1] + 0.13), color="accent", width=0.9, dash="dashed",
            label=r"\theta_1", pos="below right", at=0.28)
