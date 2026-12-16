"""A4, Chapter 6, fig:irrt-x4-plus-1. The factorization of x^4 + 1 modulo the primes below 50.

Each prime is a box labelled with p mod 8. Four small squares mean four linear factors, two long bars mean two
irreducible quadratics. The program factors x^4 + 1 over F_p for each prime p < 50: it finds the roots, and when
there are none it finds the quadratic factors by a search. It checks that 2, 17 and 41 give four linear factors, that
every other prime gives two quadratics, and that no prime leaves x^4 + 1 irreducible.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(2, 50) if all(p % q for q in range(2, p))]


def mul(f, g, p):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] = (out[i + j] + a * b) % p
    return out


def factor_x4_plus_1(p):
    """The degrees of the irreducible factors of x^4 + 1 over F_p."""
    target = [1 % p, 0, 0, 0, 1]
    roots = [r for r in range(p) if (r ** 4 + 1) % p == 0]
    if p == 2:
        assert roots == [1] and mul(mul([1, 1], [1, 1], 2), mul([1, 1], [1, 1], 2), 2) == target
        return [1, 1, 1, 1]
    if roots:
        assert len(roots) == 4
        prod = [1]
        for r in roots:
            prod = mul(prod, [-r % p, 1], p)
        assert prod == target
        return [1, 1, 1, 1]
    quads = [(a, b) for a in range(p) for b in range(p)
             if all((x * x + a * x + b) % p for x in range(p))]
    for a, b in quads:
        for c, d in quads:
            if mul([b, a, 1], [d, c, 1], p) == target:
                return [2, 2]
    return [4]


DEG = {p: factor_x4_plus_1(p) for p in PRIMES}
assert [p for p in PRIMES if DEG[p] == [1, 1, 1, 1]] == [2, 17, 41]
assert all(DEG[p] == [2, 2] for p in PRIMES if p not in (2, 17, 41))
assert all(p % 8 == 1 for p in (17, 41))

ALT = ("A row of fifteen boxes, one for each prime below 50, each labelled with the prime and with p mod 8. The boxes "
       "for 2, 17 and 41 hold four small squares, four linear factors. The other twelve boxes, for 3, 5, 7, 11, 13, "
       "19, 23, 29, 31, 37, 43 and 47, hold two long bars, two quadratic factors.")

BOX = 0.62


@figure("a4-irrt-x4-plus-1", size=(FULL, 1.5), alt=ALT)
def x4(c):
    for i, p in enumerate(PRIMES):
        x = i * (BOX + 0.1)
        lin = DEG[p] == [1, 1, 1, 1]
        c.rounded_rect(x, 0, x + BOX, BOX, 0.06, color="accent" if lin else "ink", width=0.8 if lin else 0.5)
        if lin:
            for j in range(4):
                cx, cy = x + 0.16 + 0.3 * (j % 2), 0.16 + 0.3 * (j // 2)
                c.path([(cx - 0.08, cy - 0.08), (cx + 0.08, cy - 0.08), (cx + 0.08, cy + 0.08),
                        (cx - 0.08, cy + 0.08)], closed=True, color="accent", width=0.4, fill=tint("accent", 0.4))
        else:
            for j in range(2):
                cy = 0.2 + 0.22 * j
                c.path([(x + 0.1, cy - 0.06), (x + BOX - 0.1, cy - 0.06), (x + BOX - 0.1, cy + 0.06),
                        (x + 0.1, cy + 0.06)], closed=True, color="ink", width=0.4, fill=tint("muted", 0.6))
        c.label((x + BOX / 2, BOX), str(p), pos="above", size="footnotesize")
        c.label((x + BOX / 2, 0), rf"{p % 8}", pos="below", size="scriptsize", color="muted")
    c.text((-0.25, -0.2), r"$p \bmod 8$", pos="left", size="scriptsize", color="muted", math=False)
    c.text((-0.25, BOX + 0.2), r"$p$", pos="left", size="scriptsize", math=False)
