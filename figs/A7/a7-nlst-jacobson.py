"""A7, Chapter 6, fig:nlst-jacobson. Closed points of Spec Z[x] over the primes 2, 3, 5 and 7.

Filled points: (p, x - r) for the residues r modulo p. Points on the curve of x^2 + 1 are larger: the roots of x^2 + 1
modulo p, and a hollow point for (p, x^2 + 1) when there is no root. The program finds the roots, and checks that a p
without a root gives a residue field: every nonzero a + b theta with theta^2 = -1 has the nonzero norm a^2 + b^2.
"""

from mhb.figlib import WIDE, figure, tint

PRIMES = [2, 3, 5, 7]
ROOTS = {p: [r for r in range(p) if (r * r + 1) % p == 0] for p in PRIMES}
assert ROOTS == {2: [1], 3: [], 5: [2, 3], 7: []}
for p in PRIMES:
    if not ROOTS[p]:
        assert all((a * a + b * b) % p for a in range(p) for b in range(p) if (a, b) != (0, 0))

ALT = ("Four vertical lines over the points 2, 3, 5 and 7 of a horizontal line. The columns over 2, 3, 5 and 7 hold 2, 3, 5 "
       "and 7 filled points, one for each residue. The point 1 over 2 and the points 2 and 3 over 5 are larger. Over 3 "
       "and over 7 there is one more point, large and hollow, at the top of the column, labeled x^2 + 1.")

COL = "accent"
DX, TOP, Y0 = 1.9, 7.6, -1.4


@figure("a7-nlst-jacobson", size=(WIDE * 0.9, 2.9), alt=ALT)
def spectrum(c):
    s = 0.62
    c.segment((-0.8, Y0 * s), (3 * DX + 0.9, Y0 * s), color=tint(COL, 0.45), width=1.4)
    c.label((3 * DX + 0.9, Y0 * s), r"\operatorname{Spec} \mathbb{Z}", pos="right", size="footnotesize")
    for i, p in enumerate(PRIMES):
        x = i * DX
        c.segment((x, -0.4 * s), (x, (TOP + 0.6) * s), color="muted", width=0.4)
        c.point((x, Y0 * s), f"({p})", pos="below", size="footnotesize")
        for r in range(p):
            big = r in ROOTS[p]
            c.point((x, r * s), str(r), pos="right", color=COL, r=3.0 if big else 1.7, size="scriptsize")
        if not ROOTS[p]:
            c.point((x, TOP * s), "x^2 + 1", pos="right", color=COL, r=3.0, hollow=True, size="scriptsize")
