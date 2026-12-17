"""A5, Chapter 5, fig:ffld-xq-factor. x^16 - x over F_2 as the product of its irreducible factors.

x^16 - x = x (x + 1) (x^2 + x + 1) (x^4 + x + 1) (x^4 + x^3 + 1) (x^4 + x^3 + x^2 + x + 1) over F_2. These are all
the monic irreducible polynomials over F_2 of degree 1, 2 and 4, the divisors of 4. The sixteen cells are the
sixteen elements of F_16, the roots; each factor covers as many cells as its degree. The degrees add up to
2 + 2 + 12 = 16, and the groups are F_2 (degree 1), F_4 minus F_2 (degree 2) and F_16 minus F_4 (degree 4). In
F_16 = F_2[x]/(x^4 + x + 1) the roots of x^4 + x + 1 are alpha, alpha^2, alpha^4, alpha^8, those of
x^4 + x^3 + x^2 + x + 1 are alpha^3, alpha^6, alpha^12, alpha^9, and those of x^4 + x^3 + 1 are alpha^7, alpha^14,
alpha^13, alpha^11. The program multiplies the factors, checks that each is irreducible and that the list is
complete, and checks the roots.
"""

from mhb.figlib import figure, tint


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r


def pmod(a, m):
    dm = m.bit_length()
    while a.bit_length() >= dm:
        a ^= m << (a.bit_length() - dm)
    return a


FACTORS = [0b10, 0b11, 0b111, 0b10011, 0b11001, 0b11111]
prod = 1
for f in FACTORS:
    prod = pmul(prod, f)
assert prod == (1 << 16) ^ 0b10  # x^16 + x = x^16 - x


def irreducible(f):
    d = f.bit_length() - 1
    return all(pmod(f, g) != 0 for g in range(2, 1 << d) if 0 < g.bit_length() - 1 <= d // 2)


IRR = [f for f in range(2, 1 << 5) if f.bit_length() - 1 in (1, 2, 4) and irreducible(f)]
assert sorted(IRR) == sorted(FACTORS)


def mul16(a, b):
    return pmod(pmul(a, b), 0b10011)


POW = [1]
for _ in range(14):
    POW.append(mul16(POW[-1], 0b10))


def ev(f, a):
    r, p, k = 0, 1, 0
    while f >> k:
        if f >> k & 1:
            r ^= p
        p = mul16(p, a)
        k += 1
    return r


ROOTS = {f: sorted([None if a == 0 else POW.index(a) for a in range(16) if ev(f, a) == 0],
                   key=lambda k: -1 if k is None else k) for f in FACTORS}
assert ROOTS[0b10011] == [1, 2, 4, 8] and ROOTS[0b11111] == [3, 6, 9, 12] and ROOTS[0b11001] == [7, 11, 13, 14]
assert ROOTS[0b111] == [5, 10] and ROOTS[0b10] == [None] and ROOTS[0b11] == [0]

ORDER = [(0b10, "x", [None]), (0b11, "x + 1", [0]), (0b111, "x^2 + x + 1", [5, 10]),
         (0b10011, "x^4 + x + 1", [1, 2, 4, 8]), (0b11001, "x^4 + x^3 + 1", [7, 14, 13, 11]),
         (0b11111, "x^4 + x^3 + x^2 + x + 1", [3, 6, 12, 9])]
assert all(sorted(r, key=lambda k: -1 if k is None else k) == ROOTS[f] for f, _, r in ORDER)
assert sum(len(r) for _, _, r in ORDER) == 16

ALT = ("A strip of sixteen cells, the elements of F 16, cut into six blocks, one for each irreducible factor of x to "
       "the 16 minus x over F 2. The blocks x and x plus 1 hold one cell each, 0 and 1. The block x squared plus x plus "
       "1 holds two cells, alpha to the 5 and alpha to the 10. Three blocks of four cells hold the roots of x to the 4 "
       "plus x plus 1, of x to the 4 plus x cubed plus 1, and of x to the 4 plus x cubed plus x squared plus x plus 1. "
       "Braces underneath mark F 2, then F 4 minus F 2, then F 16 minus F 4: the roots of the factors of degree 1, 2 "
       "and 4.")


def name(k):
    return "0" if k is None else ("1" if k == 0 else (r"\alpha" if k == 1 else rf"\alpha^{{{k}}}"))


@figure("a5-ffld-xq-factor", size=(5.3, 1.75), alt=ALT)
def strip(c):
    x = 0.0
    shade = {1: tint("accent", 0.85), 2: tint("accent", 0.65), 4: tint("accent", 0.45)}
    for i, (f, text, roots) in enumerate(ORDER):
        d = len(roots)
        x0 = x
        for k in roots:
            c.polygon([(x, 0), (x + 1, 0), (x + 1, 1), (x, 1)], fill=shade[d], color="muted", width=0.4)
            c.label((x + 0.5, 0.5), name(k), pos="center", size="footnotesize")
            x += 1
        c.polygon([(x0, 0), (x, 0), (x, 1), (x0, 1)], color="ink", width=0.9)
        c.label(((x0 + x) / 2, 1), text, pos="above" if d > 1 or i == 0 else "above",
                size="footnotesize", gap=4 if i != 1 else 13)
    c.brace((2, -0.1), (0, -0.1), label=r"$\mathbb{F}_2$", size="footnotesize", math=False)
    c.brace((4, -0.1), (2, -0.1), label=r"$\mathbb{F}_4 \setminus \mathbb{F}_2$", size="footnotesize",
            math=False)
    c.brace((16, -0.1), (4, -0.1), label=r"$\mathbb{F}_{16} \setminus \mathbb{F}_4$", size="footnotesize",
            math=False)
    c.view(-0.1, 16.1, -1.05, 2.2)
