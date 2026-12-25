"""A4, Chapter 5, fig:pring-content. The split 12x^2 + 18x + 6 = 6 (2x^2 + 3x + 1).

Each coefficient is drawn with its prime factors. The factors 2 and 3 that all three coefficients share make the
content 6, and the factors that are left give the primitive part 2x^2 + 3x + 1. The program factors the coefficients,
takes the least exponent of each prime as the gcd does, and checks that the primitive part has coefficients with gcd 1.
"""

from functools import reduce
from math import gcd

from mhb.figlib import FULL, figure, tint

COEFFS = [12, 18, 6]     # leading coefficient first


def factor(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


FACT = [factor(a) for a in COEFFS]
assert FACT == [[2, 2, 3], [2, 3, 3], [2, 3]]
CONTENT = 1
for p in (2, 3):
    CONTENT *= p ** min(f.count(p) for f in FACT)
assert CONTENT == 6 == reduce(gcd, COEFFS)
PRIM = [a // CONTENT for a in COEFFS]
assert PRIM == [2, 3, 1] and reduce(gcd, PRIM) == 1
REST = [[str(a // CONTENT)] if a // CONTENT > 1 else ["1"] for a in COEFFS]

ALT = ("Top: three cells holding 12, 18 and 6, the coefficients of 12x^2 + 18x + 6. Under each cell its factors: 2 "
       "times 3 times 2, 2 times 3 times 3, and 2 times 3 times 1, with the common part 2 times 3 shaded in each. "
       "Arrows lead down to the bottom row: a shaded cell 6 for the content, then the cells 2, 3 and 1 of the "
       "primitive part 2x^2 + 3x + 1.")

S = 0.9


@figure("a4-pring-content", size=(FULL, 2.3), alt=ALT)
def content(c):
    X0 = 2.2
    for k, a in enumerate(COEFFS):
        x = X0 + k * 1.6 * S
        c.path([(x, 0), (x + S, 0), (x + S, S), (x, S)], closed=True, color="muted", width=0.4)
        c.label((x + S / 2, S / 2), str(a), pos="center", size="footnotesize", gap=0)
        c.label((x + S / 2, S), ["x^2", "x", "1"][k], pos="above", size="scriptsize", color="muted")
        c.region([(x - 0.05, -0.75), (x + 0.62, -0.75), (x + 0.62, -0.35), (x - 0.05, -0.35)], color="accent",
                 k=0.35)
        c.label((x + 0.28, -0.55), r"2 \cdot 3", pos="center", size="footnotesize", gap=0)
        c.label((x + 0.62, -0.55), rf"\cdot {PRIM[k]}", pos="right", size="footnotesize", gap=1)
        c.arrow((x + S / 2, -0.9), (x + S / 2, -1.45), color="muted", width=0.5)
    c.label((X0 - 0.4, S / 2), "f", pos="left", size="footnotesize")
    y = -2.45
    c.path([(0.6, y), (0.6 + S, y), (0.6 + S, y + S), (0.6, y + S)], closed=True, color="accent", width=0.6,
           fill=tint("accent", 0.35))
    c.label((0.6 + S / 2, y + S / 2), str(CONTENT), pos="center", size="footnotesize", gap=0)
    c.label((0.6 + S / 2, y), r"\operatorname{cont}(f)", pos="below", size="scriptsize", color="muted")
    c.label((0.6 + S + 0.3, y + S / 2), r"\cdot", pos="center", size="footnotesize", gap=0)
    for k, v in enumerate(PRIM):
        x = X0 + k * 1.6 * S
        c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4)
        c.label((x + S / 2, y + S / 2), str(v), pos="center", size="footnotesize", gap=0)
    c.label((X0 + 1.6 * S + S / 2, y), r"\text{primitive part } 2x^2 + 3x + 1", pos="below", size="scriptsize",
            color="muted")
