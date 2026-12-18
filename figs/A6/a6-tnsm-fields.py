"""A6, Chapter 5, fig:tnsm-fields. The roots of x^3 - 2 and the nine numbers α_i + 2α_j that split Q(∛2) ⊗ Q(∛2).

The program computes h(t) = Res_y(y^3 - 2, (t - 2y)^3 - 2) exactly, as the determinant of the 6 by 6 Sylvester
matrix whose entries are integer polynomials in t, and checks that h = (t^3 - 54)(t^6 + 108). It checks that the two
factors have no common root (their resultant in t, computed the same way, is not 0) and that h and h' are coprime by
the Euclidean algorithm over the rationals, so h is squarefree. In floating point it checks that the three numbers
3α_i are roots of t^3 - 54 and the six numbers α_i + 2α_j with i ≠ j are roots of t^6 + 108; these positions are
the ones drawn.
"""

import cmath
from fractions import Fraction
from itertools import permutations

from mhb.figlib import FULL, figure


def padd(p, q):
    n = max(len(p), len(q))
    r = [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return padd(r, [0])


def sign(perm):
    s, seen = 1, set()
    for i in range(len(perm)):
        if i in seen:
            continue
        j, n = i, 0
        while j not in seen:
            seen.add(j)
            j, n = perm[j], n + 1
        s *= (-1) ** (n - 1)
    return s


def det(m):
    total = [0]
    for perm in permutations(range(len(m))):
        term = [sign(perm)]
        for i, j in enumerate(perm):
            term = pmul(term, m[i][j])
            if term == [0]:
                break
        total = padd(total, term)
    return total


def sylvester(f, g):
    """f, g: lists of coefficients (highest first) whose entries are polynomials in t (lowest first)."""
    m, n = len(f) - 1, len(g) - 1
    rows = [[[0]] * i + f + [[0]] * (n - 1 - i) for i in range(n)]
    rows += [[[0]] * i + g + [[0]] * (m - 1 - i) for i in range(m)]
    return rows


# g(y) = y^3 - 2; f(t - 2y) - 2 with f = x^3: (t - 2y)^3 - 2 = -8y^3 + 12t y^2 - 6t^2 y + t^3 - 2.
G = [[1], [0], [0], [-2]]
F = [[-8], [0, 12], [0, 0, -6], [-2, 0, 0, 1]]
H = det(sylvester(G, F))
H1, H2 = [-54, 0, 0, 1], [108, 0, 0, 0, 0, 0, 1]
assert H == pmul(H1, H2)
cross = det(sylvester([[c] for c in reversed(H1)], [[c] for c in reversed(H2)]))
assert cross != [0]


def pmod(p, q):
    p = [Fraction(a) for a in p]
    while len(p) >= len(q) and any(p):
        c = p[-1] / q[-1]
        k = len(p) - len(q)
        for i, b in enumerate(q):
            p[i + k] -= c * b
        p.pop()
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


a, b = [Fraction(x) for x in H], [Fraction(i * x) for i, x in enumerate(H)][1:]
while any(b):
    a, b = b, pmod(a, b)
assert len(a) == 1 and a[0] != 0

R = 2 ** (1 / 3)
ALPHA = [R * cmath.exp(2j * cmath.pi * k / 3) for k in range(3)]
DIAG = [3 * z for z in ALPHA]
OFF = {(i, j): ALPHA[i] + 2 * ALPHA[j] for i in range(3) for j in range(3) if i != j}
assert all(abs(z ** 3 - 54) < 1e-9 for z in DIAG) and all(abs(z ** 6 + 108) < 1e-9 for z in OFF.values())

ALT = ("Two panels in the complex plane. Left: the three roots α1 = ∛2, α2 and α3 of x^3 - 2 on a circle of radius "
       "∛2. Right: the nine numbers α_i + 2α_j. The three with i = j are 3α_i, on a large circle, in one colour; they "
       "are the roots of t^3 - 54. The six with i ≠ j lie on a smaller circle at the angles 30, 90, ..., 330 degrees, "
       "in a second colour; they are the roots of t^6 + 108.")


def pt(z):
    return (z.real, z.imag)


@figure("a6-tnsm-fields", size=(FULL, 3.0), panels=2, ratios=(1, 1.3), share=False, alt=ALT)
def fields(left, right):
    for c, lim in ((left, 1.7), (right, 4.4)):
        c.segment((-lim, 0), (lim, 0), color="muted", width=0.4)
        c.segment((0, -lim), (0, lim), color="muted", width=0.4)
    left.circle((0, 0), R, color="light", width=0.5)
    for k, z in enumerate(ALPHA):
        left.point(pt(z), r=2.2)
        left.label(pt(z), f"\\alpha_{k + 1}", pos=["above right", "above left", "below left"][k], size="scriptsize")
    right.circle((0, 0), 3 * R, color="light", width=0.5)
    right.circle((0, 0), 108 ** (1 / 6), color="light", width=0.5)
    for k, z in enumerate(DIAG):
        right.point(pt(z), r=2.2, color="series1")
        right.label(pt(z), f"3\\alpha_{k + 1}", pos=["above right", "above left", "below left"][k],
                    size="scriptsize", color="series1")
    for (i, j), z in OFF.items():
        ang = cmath.phase(z) * 180 / cmath.pi
        right.point(pt(z), r=2.2, color="series2")
        if abs(abs(ang) - 90) < 1:
            ang = "above right" if ang > 0 else "below right"
        right.label(pt(z), f"\\alpha_{i + 1} + 2\\alpha_{j + 1}", pos=ang, size="scriptsize", color="series2")
    right.view(-4.9, 4.9, -4.6, 4.6)
