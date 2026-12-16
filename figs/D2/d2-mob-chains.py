"""D2, Chapter 9, fig:mob-chains. The divisors of 36 with one maximal chain and one antichain.

The method: the divisors 2^a 3^b of 36 sit at x = b - a, y = a + b, so that each cover multiplies by one prime and
goes up one row. The program checks that 1 < 2 < 6 < 18 < 36 is a chain in which each step is a cover, that no one
of 4, 6, 9 divides another, and that the chain and the antichain share only the divisor 6.
"""

from mhb.figlib import FULL, figure, style

DIV = {(a, b): 2 ** a * 3 ** b for a in range(3) for b in range(3)}
assert sorted(DIV.values()) == [d for d in range(1, 37) if 36 % d == 0]
CHAIN = [1, 2, 6, 18, 36]
ANTI = [4, 6, 9]
assert all(CHAIN[i + 1] % CHAIN[i] == 0 and CHAIN[i + 1] // CHAIN[i] in (2, 3) for i in range(4))
assert all(x == y or y % x for x in ANTI for y in ANTI)
assert set(CHAIN) & set(ANTI) == {6}

ALT = ("The nine divisors of 36 in a diamond: 1 at the bottom, then 2 and 3, then 4, 6 and 9, then 12 and 18, and "
       "36 at the top. Lines join each divisor to the divisors 2 and 3 times larger. A coloured path runs 1, 2, 6, "
       "18, 36. The divisors 4, 6 and 9 in the middle row sit in coloured discs of a second colour.")


def pos(a, b):
    return (0.8 * (b - a), 0.75 * (a + b))


@figure("d2-mob-chains", size=(FULL * 0.6, 2.4), alt=ALT)
def chains(c):
    where = {d: pos(a, b) for (a, b), d in DIV.items()}
    for (a, b), d in DIV.items():
        for e in (DIV.get((a + 1, b)), DIV.get((a, b + 1))):
            if e:
                hot = d in CHAIN and e in CHAIN and CHAIN.index(e) == CHAIN.index(d) + 1
                c.segment(where[d], where[e], color="series1" if hot else "muted",
                          width=style.CURVE * 1.6 if hot else style.CTRL)
    for d, p in where.items():
        if d in ANTI:
            c.circle(p, 0.2, color="series2", width=style.VECTOR, fill="series2!20")
        else:
            c.circle(p, 0.2, color="series1" if d in CHAIN else "muted", width=style.VECTOR, fill="white")
        c.label(p, str(d), pos="center", size="footnotesize")
