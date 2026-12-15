"""T1, Chapter 3, fig:qres-pattern. The Legendre symbols (a/p) for the odd primes p < 60 and 1 <= a < p.

Row p has a cell for each a = 1, ..., p - 1, dark when a is a quadratic residue modulo p and light when it is a
nonresidue. Each row has as many dark cells as light ones. The rows with p = 1 (mod 4) read the same from both ends,
since (-1/p) = 1; the rows with p = 3 (mod 4) swap dark and light from the two ends. The program checks both facts.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(3, 60) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def leg(a, p):
    r = pow(a, (p - 1) // 2, p)
    return 1 if r == 1 else -1


for p in PRIMES:
    row = [leg(a, p) for a in range(1, p)]
    assert row.count(1) == row.count(-1)
    assert all(row[a] == (1 if p % 4 == 1 else -1) * row[p - 2 - a] for a in range(p - 1))

ALT = ("A staircase table. Each row is an odd prime p from 3 to 59 and has p minus 1 cells for a from 1 to p minus 1. "
       "Cells of quadratic residues are dark blue and cells of nonresidues are pale. Half of each row is dark. Rows "
       "for p equal to 1 modulo 4 are symmetric about their middle.")


@figure("t1-qres-pattern", size=(FULL, 2.3), alt=ALT)
def table(c):
    w, h = 0.105, 0.13
    for i, p in enumerate(PRIMES):
        y = -i * h
        c.label((-0.02, y), str(p), pos="left", size="scriptsize", color="series2" if p % 4 == 1 else "ink")
        for a in range(1, p):
            x = (a - 0.5) * w
            fill = tint("series1", 0.1) if leg(a, p) == 1 else tint("series1", 0.85)
            c.rounded_rect(x - w / 2 + 0.006, y - h / 2 + 0.008, x + w / 2 - 0.006, y + h / 2 - 0.008, 0.01,
                           color=fill, width=0.1, fill=fill)
    for a in (1, 10, 20, 30, 40, 50):
        c.label(((a - 0.5) * w, 0.1), str(a), pos="above", size="scriptsize", color="muted")
    c.text((-0.35, 0.16), r"$p$", pos="center", size="footnotesize")
    c.text((27 * w, 0.42), r"$a$", pos="center", size="footnotesize")
