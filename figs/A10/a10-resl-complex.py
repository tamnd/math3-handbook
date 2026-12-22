"""A10, Chapter 3, fig:resl-complex. The step of the induction that resolves a complex by injective objects.

S is the pushout of X = I^n/B^n(I) and C^{n+1} over Y = C^n/B^n(C), and S embeds in I^{n+1}. The program checks
lem:resl-pushout on cyclic groups: j_C is one to one, and v and j_C give isomorphisms of the kernels and cokernels.
"""

from itertools import product

from mhb.figlib import FULL, figure

for y, k, m in product((2, 3, 4, 6), (1, 2, 3), (2, 4, 6, 9, 12)):
    big = y * k                                       # v: Z/y -> Z/(yk) is multiplication by k
    for e in range(m):
        if e * y % m:
            continue
        R = {(k * t % big, -e * t % m) for t in range(y)}
        coset = lambda a, b: min(((a + r) % big, (b + s) % m) for r, s in R)
        jX = {a: coset(a, 0) for a in range(big)}
        jC = {b: coset(0, b) for b in range(m)}
        S = {coset(a, b) for a in range(big) for b in range(m)}
        assert len(set(jC.values())) == m
        assert {a for a in jX if jX[a] == (0, 0)} == {k * t % big for t in range(y) if e * t % m == 0}
        assert len(S) * len({e * t % m for t in range(y)}) == m * len(set(jX.values()))

ALT = ("The lower row is C with the degrees n minus 1 and n, then the quotient of C n by its coboundaries, then C n plus "
       "1. Above it is the row of I with the same terms, and the vertical arrows are u, u and v. The new part is "
       "colored: an arrow from the quotient of I n to the pushout S, an arrow from C n plus 1 up to S, and an arrow "
       "from S up to I n plus 1.")

X = [0.0, 1.55, 3.45, 5.35]
YC, YI, YT = 0.0, 1.25, 2.3


@figure("a10-resl-complex", size=(FULL, 2.6), alt=ALT)
def staircase(c):
    for x, a, b in ((X[0], "C^{n-1}", "I^{n-1}"), (X[1], "C^n", "I^n"), (X[2], "C^n/B^n(C)", "I^n/B^n(I)")):
        c.label((x, YC), a, pos="center")
        c.label((x, YI), b, pos="center")
    c.label((X[3], YC), "C^{n+1}", pos="center")
    c.label((X[3], YI), "S", pos="center", color="accent")
    c.label((X[3], YT), "I^{n+1}", pos="center", color="accent")
    for y in (YC, YI):
        c.arrow((X[0] - 0.95, y), (X[0] - 0.4, y), color="muted", width=0.6)
        c.arrow((X[0] + 0.4, y), (X[1] - 0.26, y), width=0.7, label="d", pos="above", at=0.5)
        c.arrow((X[1] + 0.26, y), (X[2] - 0.64, y), width=0.7)
        c.arrow((X[1] + 0.26, y), (X[2] - 0.72, y), width=0.7)
    c.arrow((X[2] + 0.64, YC), (X[3] - 0.4, YC), width=0.7, label="e", pos="above", at=0.5)
    c.arrow((X[3] + 0.4, YC), (X[3] + 0.95, YC), color="muted", width=0.6)
    for x, n in ((X[0], "u^{n-1}"), (X[1], "u^n"), (X[2], "v")):
        c.arrow((x, YC + 0.22), (x, YI - 0.22), width=0.7, label=n, pos="right", at=0.5)
    c.arrow((X[2] + 0.64, YI), (X[3] - 0.22, YI), color="accent", width=1.0, label="j_X", pos="above", at=0.5)
    c.arrow((X[3], YC + 0.22), (X[3], YI - 0.22), color="accent", width=1.0, label="j_C", pos="right", at=0.5)
    c.arrow((X[3], YI + 0.22), (X[3], YT - 0.22), color="accent", width=1.0)
