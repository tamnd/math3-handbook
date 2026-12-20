"""A6, Chapter 13, fig:csa-norm-mod-p. The zeros of x^2 + y^2 + 1 in F_p^2 for p = 3, 5, 7.

Each panel is the p by p grid of F_p^2 with x to the right and y up. A dot marks each point with x^2 + y^2 + 1 = 0
in F_p; the counts are 4, 4 and 8 (for odd p the count is p - (-1/p), so 3 + 1, 5 - 1 and 7 + 1). The ringed dot is
the first zero in the order of (x, y): (1, 1) for p = 3, (0, 2) for p = 5 and (2, 3) for p = 7, the points the text
uses for the matrices of eq:csa-fp-matrices. The program computes the zeros, checks the counts against the formula
and the list, and checks the ringed points.
"""

from mhb.figlib import FULL, figure

PRIMES = (3, 5, 7)
ZEROS = {p: [(x, y) for x in range(p) for y in range(p) if (x * x + y * y + 1) % p == 0] for p in PRIMES}
assert [len(ZEROS[p]) for p in PRIMES] == [4, 4, 8]
for p in PRIMES:
    legendre = 1 if p % 4 == 1 else -1
    assert len(ZEROS[p]) == p - legendre
FIRST = {p: ZEROS[p][0] for p in PRIMES}
assert FIRST == {3: (1, 1), 5: (0, 2), 7: (2, 3)}

ALT = ("Three square grids of points, of sizes 3 by 3, 5 by 5 and 7 by 7, for p equal to 3, 5 and 7. Dots mark the "
       "points x, y with x squared plus y squared plus 1 equal to 0 mod p: 4 dots for p = 3, 4 for p = 5 and 8 for "
       "p = 7. A ring marks the point 1, 1 for p = 3, the point 0, 2 for p = 5 and the point 2, 3 for p = 7.")


@figure("a6-csa-norm-mod-p", size=(FULL, 2.2), panels=3, ratios=(3, 5, 7), alt=ALT)
def norm_mod_p(cs):
    for c, p in zip(cs, PRIMES):
        for x in range(p):
            for y in range(p):
                if (x, y) in ZEROS[p]:
                    c.point((x, y), color="accent", r=2.4)
                else:
                    c.point((x, y), color="light", r=1.0)
        c.circle(FIRST[p], 0.38, color="ink", width=0.6)
        for x in range(p):
            c.label((x, -0.9), str(x), pos="center", size="scriptsize", color="muted")
        for y in range(p):
            c.label((-0.9, y), str(y), pos="center", size="scriptsize", color="muted")
        c.label(((p - 1) / 2, p - 0.2), rf"p = {p}", pos="center", size="footnotesize")
