"""A5, Chapter 12, fig:igal-opening. The subfields F_(p^n) of the algebraic closure of F_p for the divisors n of 24.

F_(p^m) lies in F_(p^n) exactly when m divides n. The divisors of 24 are 2^a 3^b with a <= 3 and b <= 1. An edge joins
n to 2n (degree 2) or to 3n (degree 3). The height of a field is proportional to log2 of its degree n over F_p, as
in the lattices of Chapter 7. Dotted lines lead up from F_(p^3), F_(p^6), F_(p^8), F_(p^12) and F_(p^24) toward
F_(p^9), F_(p^18), F_(p^16), F_(p^36), F_(p^48) and F_(p^72), and on to the whole closure.
"""

import math

from mhb.figlib import figure

DIVS = [n for n in range(1, 25) if 24 % n == 0]
assert DIVS == [1, 2, 3, 4, 6, 8, 12, 24]
EDGES = [(m, n) for m in DIVS for n in DIVS if n % m == 0 and n // m in (2, 3)]
assert len(EDGES) == 10      # 4 x 2 grid of divisors: 3 * 2 edges of degree 2 and 4 of degree 3
assert sum(1 for m, n in EDGES if n // m == 2) == 6


def exps(n):
    a = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    return a, (1 if n == 3 else 0)


def pos(n):
    a, b = exps(n)
    return (1.25 * b - 0.75 * a, 0.62 * math.log2(n))


def name(n):
    return r"\mathbb{F}_{p}" if n == 1 else r"\mathbb{F}_{p^{%d}}" % n


ALT = ("A lattice of eight boxes for the fields F p to the n, n dividing 24, with F p at the bottom. Edges going up "
       "to the left double n and carry the label 2: 1, 2, 4, 8 on the left side, 3, 6, 12, 24 on the right side. "
       "Edges going up to the right triple n and carry the label 3. F p to the 24 is at the top. Short dotted "
       "stubs leave the lattice upward from the boxes on its edge, and the algebraic closure of F p is named above.")


@figure("a5-igal-opening", size=(4.25, 3.1), alt=ALT)
def opening(c):
    for m, n in EDGES:
        (x0, y0), (x1, y1) = pos(m), pos(n)
        c.segment((x0, y0), (x1, y1), color="ink", width=0.6)
        d = n // m
        c.label(((x0 + x1) / 2, (y0 + y1) / 2), str(d), pos="left" if d == 2 else "right",
                size="footnotesize", color="accent")
    for n in DIVS:
        for d in (2, 3):
            if 24 % (n * d):          # the edge to n*d leaves the lattice: a dotted stub
                (x0, y0), (x1, y1) = pos(n), (pos(n)[0] + (1.25 if d == 3 else -0.75), pos(n)[1] + 0.62 * math.log2(d))
                t0, t1 = 0.3, 0.62
                c.segment((x0 + t0 * (x1 - x0), y0 + t0 * (y1 - y0)), (x0 + t1 * (x1 - x0), y0 + t1 * (y1 - y0)),
                          color="muted", width=0.6, dash="dotted")
    c.label((-0.6, 0.62 * math.log2(24) + 0.85), r"\overline{\mathbb{F}}_{p}", pos="center", size="footnotesize")
    for n in DIVS:
        x, y = pos(n)
        w = 0.42 if n < 10 else 0.48
        c.rounded_rect(x - w, y - 0.19, x + w, y + 0.19, 0.07, color="ink", width=0.6, fill="white")
        c.label((x, y), name(n), pos="center", size="footnotesize")
    c.view(-3.0, 2.6, -0.35, 4.0)
