"""A5, Chapter 7, fig:cycl-divisors. The divisor lattice of 12 with the cyclotomic polynomial at each divisor.

The divisors 1, 2, 3, 4, 6, 12 of 12 are drawn by their powers of 2 (up and to the left) and of 3 (up and to the
right), as in fig:ffld-lattices. At the divisor d stands Phi_d. The shaded set is the divisors of 6, whose Phi_d
multiply to x^6 - 1. The program computes each Phi_d by dividing x^d - 1 by the Phi_e with e a proper divisor of
d, and checks the products for x^6 - 1 and x^12 - 1.
"""

from mhb.figlib import figure


def mul(f, g):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i + j] += a * b
    return h


def div(f, g):  # exact division by a monic g, coefficients from the constant term
    f = f[:]
    q = [0] * (len(f) - len(g) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = f[i + len(g) - 1]
        for j, b in enumerate(g):
            f[i + j] -= q[i] * b
    assert not any(f)
    return q


def xn1(n):
    return [-1] + [0] * (n - 1) + [1]


D = [d for d in range(1, 13) if 12 % d == 0]
PHI = {}
for d in D:
    f = xn1(d)
    for e in D:
        if e < d and d % e == 0:
            f = div(f, PHI[e])
    PHI[d] = f
assert PHI[1] == [-1, 1] and PHI[2] == [1, 1] and PHI[3] == [1, 1, 1] and PHI[4] == [1, 0, 1]
assert PHI[6] == [1, -1, 1] and PHI[12] == [1, 0, -1, 0, 1]
for n in (6, 12):
    p = [1]
    for d in D:
        if n % d == 0:
            p = mul(p, PHI[d])
    assert p == xn1(n)

EDGES = [(m, n) for m in D for n in D if n % m == 0 and n // m in (2, 3)]
assert len(EDGES) == 7
SHADED = [d for d in D if 6 % d == 0]
assert SHADED == [1, 2, 3, 6]
TEXT = {1: "x - 1", 2: "x + 1", 3: "x^2 + x + 1", 4: "x^2 + 1", 6: "x^2 - x + 1", 12: "x^4 - x^2 + 1"}


def pos(d):
    a = {1: 0, 2: 1, 3: 0, 4: 2, 6: 1, 12: 2}[d]
    b = 1 if d % 3 == 0 else 0
    return (-1.45 * a + 1.6 * b, 1.0 * a + 1.15 * b)


ALT = ("A diagram of six boxes joined by lines, the divisors of 12 ordered by divisibility. At the bottom Phi 1 = x "
       "minus 1; above it Phi 2 = x plus 1 to the left and Phi 3 = x squared plus x plus 1 to the right; above those "
       "Phi 4 = x squared plus 1 and Phi 6 = x squared minus x plus 1; at the top Phi 12 = x to the fourth minus x "
       "squared plus 1. A shaded region covers Phi 1, Phi 2, Phi 3 and Phi 6, whose product is x to the sixth minus "
       "1.")


@figure("a5-cycl-divisors", size=(4.6, 2.7), alt=ALT)
def divisors(c):
    corners = [pos(1), pos(3), pos(6), pos(2)]
    pad = [(0, -0.42), (1.05, 0), (0, 0.42), (-1.05, 0)]
    c.region([(x + u, y + v) for (x, y), (u, v) in zip(corners, pad)], color="accent", k=0.85)
    for m, n in EDGES:
        c.segment(pos(m), pos(n), color="ink", width=0.6)
    for d in D:
        x, y = pos(d)
        w = 0.1 + 0.085 * (len(TEXT[d]) + 6)
        c.rounded_rect(x - w, y - 0.2, x + w, y + 0.2, 0.08, color="accent" if d in SHADED else "ink", width=0.6,
                       fill="white")
        c.label((x, y), rf"\Phi_{{{d}}} = {TEXT[d]}", pos="center", size="footnotesize")
    c.label((pos(6)[0] + 1.15, pos(6)[1] - 0.45), r"x^6 - 1", pos="right", color="accent", size="footnotesize")
    c.view(-4.2, 3.4, -0.5, 3.5)
