"""A8, Chapter 2, fig:msk-fields. For which characteristics is k[S_3] semisimple?

For p in 0, 2, 3, 5, 7 the program decides four things over the prime field (Q for p = 0). Whether p divides 6. Whether
k[S_3] is semisimple: when p divides 6, it checks that N = sum of the group elements acts on the regular
representation as a nonzero matrix with N^2 = 6N = 0, so k[S_3] is not semisimple by the converse of Maschke's
theorem; when p does not divide 6, Maschke's theorem applies. Whether the plane of the triangle, with the integer
matrices of Chapter 1, is irreducible: an invariant line would be an eigenline of r, and the program tries every line
over F_p, and over Q it uses that x^2 + x + 1 has no rational root. Whether the sign differs from the trivial
representation: -1 differs from 1 when p is not 2.
"""

from fractions import Fraction
from itertools import permutations

from mhb.figlib import FULL, figure

S3 = list(permutations(range(3)))


def compose(a, b):
    return tuple(a[b[i]] for i in range(3))


def regular_sum(p):
    """The matrix of N = sum_g g on k[S_3], with entries mod p."""
    n = len(S3)
    M = [[0] * n for _ in range(n)]
    for g in S3:
        for j, x in enumerate(S3):
            M[S3.index(compose(g, x))][j] += 1
    return [[x % p if p else x for x in r] for r in M]


def mul(a, b, p):
    n = len(a)
    out = [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    return [[x % p if p else x for x in r] for r in out]


PLANE = [[[0, -1], [1, -1]], [[0, 1], [1, 0]]]


def plane_irreducible(p):
    if p == 0:
        # an invariant line is an eigenline of r, and x^2 + x + 1 has no rational root (its roots are +-1 at most)
        return all(Fraction(x) ** 2 + x + 1 != 0 for x in (1, -1))
    for v in [(1, b) for b in range(p)] + [(0, 1)]:
        if all((m[0][0] * v[0] + m[0][1] * v[1]) * v[1] % p == (m[1][0] * v[0] + m[1][1] * v[1]) * v[0] % p
               for m in PLANE):
            return False
    return True


ROWS = []
for p in (0, 2, 3, 5, 7):
    divides = p in (2, 3)
    N = regular_sum(p)
    assert mul(N, N, p) == [[6 * x % p if p else 6 * x for x in r] for r in N]
    if divides:
        assert mul(N, N, p) == [[0] * 6] * 6 and any(any(r) for r in N)
    ROWS.append((p, divides, not divides, plane_irreducible(p), p != 2))
assert [r[3] for r in ROWS] == [True, True, False, True, True]

ALT = ("A table with five rows, for the characteristics 0, 2, 3, 5 and 7, and four columns: p divides 6; k S 3 is "
       "semisimple; the plane of the triangle is irreducible; the sign differs from the trivial representation. Row 0: "
       "no, yes, yes, yes. Row 2: yes, no, yes, no. Row 3: yes, no, no, yes. Rows 5 and 7: no, yes, yes, yes.")

HEAD = [r"p \mid 6", r"k[S_3] \text{ semisimple}", r"\text{plane irreducible}", r"\text{sign} \ne \text{trivial}"]


@figure("a8-msk-fields", size=(FULL, 1.8), alt=ALT)
def fields(c):
    w0, w, h = 1.6, 2.7, 0.62
    c.label((w0 / 2, 0.35), r"\operatorname{char} k", pos="center", size="footnotesize")
    for j, t in enumerate(HEAD):
        c.label((w0 + (j + 0.5) * w, 0.35), t, pos="center", size="footnotesize")
    for i, row in enumerate(ROWS):
        y = -i * h
        c.label((w0 / 2, y - h / 2), str(row[0]), pos="center", size="footnotesize")
        for j, val in enumerate(row[1:]):
            x = w0 + j * w
            col = "series1" if val else "series2"
            c.polygon([(x + 0.05, y - 0.05), (x + w - 0.05, y - 0.05), (x + w - 0.05, y - h + 0.05),
                       (x + 0.05, y - h + 0.05)], fill=f"{col}!25", color=None)
            c.text((x + w / 2, y - h / 2), "yes" if val else "no", size="footnotesize")
    c.segment((0, 0), (w0 + 4 * w, 0), color="muted", width=0.6)
