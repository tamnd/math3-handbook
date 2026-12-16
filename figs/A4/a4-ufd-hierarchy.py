"""A4, Chapter 4, fig:ufd-hierarchy. The classes of domains as nested boxes.

The boxes are, from outside in: domains, UFDs, PIDs, Euclidean domains and fields. Each band names examples that lie in
it and in no smaller class. The program checks two of the claims by computation. In Z[sqrt(-5)] no element has norm 2
or 3, so 2 * 3 = (1 + sqrt(-5))(1 - sqrt(-5)) are two factorizations into irreducibles that differ. In Z[i] the nearest
lattice point to a quotient gives a remainder of norm at most half the norm of the divisor.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

# Z[sqrt(-5)]: a^2 + 5b^2 is never 2 or 3, and the norms of 2, 3, 1 +- sqrt(-5) are 4, 9, 6, 6.
assert not any(a * a + 5 * b * b in (2, 3) for a in range(-3, 4) for b in range(-2, 3))
assert (2 * 2, 3 * 3, 1 + 5, 1 + 5) == (4, 9, 6, 6)


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


# Z[i]: division with remainder of norm at most N(b)/2, for all a, b with small coordinates.
for a1 in range(-5, 6):
    for a2 in range(-5, 6):
        for b1 in range(-4, 5):
            for b2 in range(-4, 5):
                n = b1 * b1 + b2 * b2
                if n == 0:
                    continue
                x, y = a1 * b1 + a2 * b2, a2 * b1 - a1 * b2
                q1, q2 = nearest(Fraction(x, n)), nearest(Fraction(y, n))
                r1, r2 = a1 - (q1 * b1 - q2 * b2), a2 - (q1 * b2 + q2 * b1)
                assert 2 * (r1 * r1 + r2 * r2) <= n

BANDS = [
    ("domains", r"\mathbb{Z}[\sqrt{-5}]"),
    ("UFDs", r"\mathbb{Z}[x], \ F[x, y]"),
    ("PIDs", r"\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]"),
    ("Euclidean domains", r"\mathbb{Z}, \ F[x], \ \mathbb{Z}[i]"),
    ("fields", r"\mathbb{Q}, \ \mathbb{F}_p"),
]

ALT = ("Five nested boxes. The outer box is labelled domains, with the example Z adjoined the square root of -5. "
       "Inside it is the box of UFDs, with Z[x] and F[x, y]. Inside that is the box of PIDs, with Z adjoined one half "
       "of 1 plus the square root of -19. Inside that is the box of Euclidean domains, with Z, F[x] and Z[i]. The "
       "inner box is the fields, with Q and F_p.")


@figure("a4-ufd-hierarchy", size=(FULL, 2.9), alt=ALT)
def hierarchy(c):
    for k, (name, ex) in enumerate(BANDS):
        x0, x1, y0, y1 = 0.55 * k, 12 - 0.55 * k, 0.18 * k, 6.5 - 0.95 * k
        c.rounded_rect(x0, y0, x1, y1, 0.3, color="accent" if k == 4 else "ink", width=0.7)
        if k == 4:
            c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent")
        yt = y1 - 0.48
        c.text((x0 + 0.25, yt), name, pos="right", size="footnotesize")
        c.label((x1 - 0.25, yt), ex, pos="left", size="footnotesize")
