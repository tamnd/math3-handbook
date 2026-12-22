"""T2, Chapter 8, fig:qfld-genus. The class group of discriminant -56 in two genera.

The program lists the reduced forms, multiplies each class with that of [3, 2, 5] by a direct search for a common b,
and checks that the group is cyclic of order 4. It finds the residues modulo 56 of the primes below 4000 that the forms
take, and checks that they are the same for two forms of one genus and different for the two genera.
"""

import math

from mhb.figlib import FULL, figure

D = -56


def reduce(f):
    a, b, c = f
    while True:
        k = math.ceil((b - a) / (2 * a))
        b, c = b - 2 * a * k, a * k * k - b * k + c
        if c < a:
            a, b, c = c, -b, a
        elif a == c and b < 0:
            return (a, -b, c)
        else:
            return (a, b, c)


def times_c(f):
    """The class of f times that of [3, 2, 5]: write f with a first coefficient a prime to 6, then take a common b."""
    for x in range(-9, 10):
        for y in range(-9, 10):
            a = f[0] * x * x + f[1] * x * y + f[2] * y * y
            if math.gcd(x, y) == 1 and math.gcd(a, 6) == 1 and a > 1:
                z, w = next((z, w) for z in range(-20, 21) for w in range(-20, 21) if x * w - y * z == 1)
                b = 2 * f[0] * x * z + f[1] * (x * w + y * z) + 2 * f[2] * y * w
                B = next(B for B in range(6 * a) if (B - b) % (2 * a) == 0 and (B - 2) % 6 == 0)
                return reduce((3 * a, B, (B * B - D) // (12 * a)))


FORMS = [(1, 0, 14), (3, 2, 5), (2, 0, 7), (3, -2, 5)]
assert all(times_c(FORMS[k]) == FORMS[(k + 1) % 4] for k in range(4))
R = range(-65, 66)
PRIME = {p for p in range(3, 4000) if p != 7 and all(p % q for q in range(2, int(p ** 0.5) + 1))}
RES = {(a, b, c): sorted({v % 56 for v in {a * x * x + b * x * y + c * y * y for x in R for y in R} & PRIME})
       for a, b, c in FORMS}
assert RES[(1, 0, 14)] == RES[(2, 0, 7)] == [1, 9, 15, 23, 25, 39]
assert RES[(3, 2, 5)] == RES[(3, -2, 5)] == [3, 5, 13, 19, 27, 45]

ALT = ("Two boxes. The left box, the principal genus, has the forms [1, 0, 14] and [2, 0, 7], and below it are the "
       "residues 1, 9, 15, 23, 25, 39. The right box has the forms [3, 2, 5] and [3, -2, 5], and below it are the "
       "residues 3, 5, 13, 19, 27, 45. Four arrows go from box to box and visit the forms in a ring.")


@figure("t2-qfld-genus", size=(FULL, 2.5), alt=ALT)
def plot(c):
    at = {(1, 0, 14): (0, 2.6), (2, 0, 7): (0, 0.4), (3, 2, 5): (7, 2.6), (3, -2, 5): (7, 0.4)}
    for x, name, col in ((0, "principal genus", "accent"), (7, "second genus", "ink")):
        c.rounded_rect(x - 1.6, -0.3, x + 1.6, 3.3, 0.25, color=col, width=0.9)
        c.text((x, 3.35), name, pos="above", color=col, size="footnotesize")
    for f, p in at.items():
        c.label(p, "[%d, %d, %d]" % f, pos="center")
    for k, f in enumerate(FORMS):
        (x0, y0), (x1, y1) = at[f], at[FORMS[(k + 1) % 4]]
        s = 1 if x1 > x0 else -1
        L = 1.05 / 7
        c.arrow((x0 + 1.05 * s, y0 + L * (y1 - y0)), (x1 - 1.05 * s, y1 - L * (y1 - y0)), color="muted", width=0.9)
    c.text((0, -0.4), "$1, 9, 15, 23, 25, 39$", pos="below", size="footnotesize")
    c.text((7, -0.4), "$3, 5, 13, 19, 27, 45$", pos="below", size="footnotesize")
