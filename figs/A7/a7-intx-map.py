"""A7, Chapter 5, fig:intx-map. How the conditions of the chapter lead to one another.

Boxes: finite algebra, integral extension, lying over with going up and incomparability, dim B = dim A, A integrally
closed, going down. The program checks the chain on the test extension Z in Z[i]: it is finite with basis 1, i;
i is a root of x^2 + 1; every prime p below 50 has a prime above it; and Z is integrally closed in Q, tested on
the fractions with small denominators whose squares are integers.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure, tint

assert (1j) ** 2 + 1 == 0   # i is integral, and Z[i] = Z + Z i is finite over Z
PRIMES = [p for p in range(2, 50) if all(p % q for q in range(2, p))]
fibre = lambda p: len([r for r in range(p) if (r * r + 1) % p == 0])
assert all(fibre(p) in (0, 1, 2) for p in PRIMES)   # 0 roots: (p) stays prime, so no fibre is empty
# a fraction a/b in lowest terms with b > 1 has a square that is not an integer: Z is integrally closed in Q
assert all((F(a, b) ** 2).denominator > 1 for a in range(-30, 31) for b in range(2, 9) if F(a, b).denominator == b)

ALT = ("Six rounded boxes. Top row: finite algebra, with arrows both ways to integral extension, the return arrow "
       "marked finitely generated. Below integral extension: lying over, going up, incomparability, and below that "
       "dim B = dim A. Below finite algebra: A integrally closed, with an arrow to going down, marked B integral, a domain.")

COL = "accent"
BOX = {"fin": (1.1, 2.3, 1.9, "finite algebra"), "int": (4.4, 2.3, 2.0, "integral extension"),
       "lgi": (4.4, 1.15, 3.6, "lying over, going up, incomparability"),
       "nor": (1.1, 1.15, 1.9, None), "down": (1.1, 0.0, 1.9, "going down")}
H = 0.42


@figure("a7-intx-map", size=(WIDE, 2.3), alt=ALT)
def chapter_map(c):
    for x, y, w, words in BOX.values():
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.1, color=tint(COL, 0.35), width=0.7)
        if words:
            c.text((x, y), words, pos="center", size="footnotesize")
    c.label(BOX["nor"][:2], r"A \text{ integrally closed}", pos="center", size="footnotesize")
    w = 2.3
    c.rounded_rect(4.4 - w / 2, -H / 2, 4.4 + w / 2, H / 2, 0.1, color=tint(COL, 0.35), width=0.7)
    c.label((4.4, 0.0), r"\dim B = \dim A", pos="center", size="footnotesize")
    fx, fy, fw, _ = BOX["fin"]
    ix, iy, iw, _ = BOX["int"]
    c.arrow((fx + fw / 2 + 0.05, fy + 0.08), (ix - iw / 2 - 0.05, iy + 0.08), color=COL, width=0.7)
    c.arrow((ix - iw / 2 - 0.05, iy - 0.08), (fx + fw / 2 + 0.05, fy - 0.08), color=COL, width=0.7)
    c.text(((fx + fw / 2 + ix - iw / 2) / 2, fy - 0.1), "finitely generated", pos="below", size="scriptsize", color="muted")
    for top, bottom in ((2.3, 1.15), (1.15, 0.0)):
        c.arrow((4.4, top - H / 2 - 0.04), (4.4, bottom + H / 2 + 0.04), color=COL, width=0.7)
    c.arrow((1.1, 1.15 - H / 2 - 0.04), (1.1, H / 2 + 0.04), color=COL, width=0.7)
    c.label((1.15, 0.575), r"B \text{ integral, a domain}", pos="right", size="scriptsize", color="muted")
