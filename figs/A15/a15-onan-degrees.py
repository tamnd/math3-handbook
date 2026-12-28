"""A15, Chapter 10, fig:onan-degrees. The degrees up to 1000 of the primitive groups of each type.

Affine: the prime powers. Almost simple: S_n for each n from 5 on. Diagonal: the orders of the nonabelian simple groups, by the
list of Section 4.7. Product: the powers m^l with m at least 5 and l at least 2. Twisted wreath: the degree is at least 3600."""

from mhb.figlib import figure

TOP = 1000


def prime_power(n):
    p = next(d for d in range(2, n + 1) if n % d == 0)
    while n % p == 0:
        n //= p
    return n == 1


AFFINE = [n for n in range(2, TOP + 1) if prime_power(n)]
DIAGONAL = [60, 168, 360, 504, 660]
PRODUCT = sorted({m ** l for m in range(5, 32) for l in range(2, 5) if m ** l <= TOP})
assert len(AFFINE) == 193 and len(PRODUCT) == 32 and PRODUCT[0] == 25 and 5 ** 5 > TOP and 60 ** 2 > TOP
# the orders of PSL_2(q) for q = 4, 7, 9, 8, 11
for q, d, order in ((4, 1, 60), (7, 2, 168), (9, 2, 360), (8, 1, 504), (11, 2, 660)):
    assert q * (q * q - 1) // d == order

ROWS = [("affine", AFFINE), ("almost simple", range(5, TOP + 1)), ("diagonal", DIAGONAL), ("product", PRODUCT),
        ("twisted wreath", [])]
ALT = ("Five horizontal lines over an axis from 0 to 1000. The marks of the affine type are dense at the left end and stay "
       "frequent up to 1000. The line of the almost simple type is a full bar from 5 to 1000. The diagonal type has five marks, at "
       "60, 168, 360, 504 and 660. The product type has 32 marks: they are close together at the left end and get farther apart. "
       "The line of the twisted wreath type has no mark.")


@figure("a15-onan-degrees", size=(5.08, 2.4), alt=ALT)
def degrees(c):
    s, h = 1 / 100, 0.24
    for i, (name, ns) in enumerate(ROWS):
        y = 0.95 * (4 - i)
        c.segment((0, y), (5 * s if name == "almost simple" else 10, y), color="muted", width=0.4)
        c.text((-0.2, y), name, pos="left", size="footnotesize")
        if name == "almost simple":
            c.region([(5 * s, y - h), (10, y - h), (10, y + h), (5 * s, y + h)], k=0.0)
        else:
            for n in ns:
                c.segment((n * s, y - h), (n * s, y + h), color="accent", width=0.5 if name == "affine" else 0.9)
    c.segment((0, -0.6), (10, -0.6), width=0.5)
    for n in range(0, TOP + 1, 200):
        c.tick((n * s, -0.6))
        c.label((n * s, -0.68), str(n), pos="below", size="footnotesize")
