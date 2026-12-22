"""T2, Chapter 8, fig:qfld-opening. The primes below 200 prime to 20 in columns by their residue modulo 20.

The program finds by search which of these primes are x^2 + 5y^2 or 2x^2 + 2xy + 3y^2. It checks that no prime is both,
and that the residues 1, 9 give the first form, 3, 7 the second form, and 11, 13, 17, 19 neither.
"""

from mhb.figlib import FULL, figure

R = range(-15, 16)
ONE = {x * x + 5 * y * y for x in R for y in R}
TWO = {2 * x * x + 2 * x * y + 3 * y * y for x in R for y in R}
PRIMES = [p for p in range(3, 200) if all(p % q for q in range(2, p)) and p != 5]
COLUMNS = (1, 9, 3, 7, 11, 13, 17, 19)
KIND = {}
for p in PRIMES:
    assert not (p in ONE and p in TWO)
    KIND[p] = "one" if p in ONE else "two" if p in TWO else "none"
    assert KIND[p] == ("one" if p % 20 in (1, 9) else "two" if p % 20 in (3, 7) else "none")
assert len(PRIMES) == 44

ALT = ("Eight columns of primes below 200, for the residues 1, 9, 3, 7, 11, 13, 17 and 19 modulo 20. In the columns 1 "
       "and 9 all marks are filled points, in the columns 3 and 7 all marks are squares, and in the other four columns "
       "all marks are small crosses. No column has two kinds of marks.")


@figure("t2-qfld-opening", size=(FULL, 2.7), alt=ALT)
def plot(c):
    step, s = 1.6, 0.026
    for k, r in enumerate(COLUMNS):
        x = step * k
        c.segment((x, 0), (x, 200 * s + 0.1), color="light", width=0.5)
        c.label((x, 0), str(r), pos="below", size="footnotesize")
        for p in PRIMES:
            if p % 20 != r:
                continue
            y, e = p * s, 0.075
            if KIND[p] == "one":
                c.point((x, y), color="accent", r=2.3)
            elif KIND[p] == "two":
                c.path([(x - e, y - e), (x + e, y - e), (x + e, y + e), (x - e, y + e)], closed=True, color="ink",
                       fill="white", width=0.9)
            else:
                c.segment((x - e, y - e), (x + e, y + e), color="muted", width=0.7)
                c.segment((x - e, y + e), (x + e, y - e), color="muted", width=0.7)
            c.label((x + 0.08, y), str(p), pos="right", size="scriptsize",
                    color="muted" if KIND[p] == "none" else "ink")
    top = 200 * s + 0.35
    c.label((step * 0.5, top), "x^2 + 5y^2", pos="above", color="accent", size="footnotesize")
    c.label((step * 2.5, top), "2x^2 + 2xy + 3y^2", pos="above", size="footnotesize")
    c.text((step * 5.5, top), "neither form", pos="above", color="muted", size="footnotesize")
    c.text((step * 3.5, -0.5), "residue modulo 20", pos="below", size="footnotesize")
