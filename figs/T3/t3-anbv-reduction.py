"""T3, Chapter 11, fig:anbv-reduction. The four characters modulo 12 and the primitive characters that induce them.

The program checks that the characters are multiplicative, that they agree with the primitive ones at the n prime to 12,
and that the pair with the conductor 12 has the same rows."""

from math import gcd

from mhb.figlib import FULL, figure

PRIMITIVE = [(1, [1]), (3, [0, 1, -1]), (4, [0, 1, 0, -1]), (12, [0, 1, 0, 0, 0, -1, 0, -1, 0, 0, 0, 1])]
STAR = [[v[n % r] for n in range(1, 13)] for r, v in PRIMITIVE]
CHI = [[s if gcd(n, 12) == 1 else 0 for n, s in enumerate(row, 1)] for row in STAR]
for row in CHI:
    assert all(row[m * n % 12 - 1] == row[m - 1] * row[n - 1] for m in range(1, 13) for n in range(1, 13))
assert CHI[3] == STAR[3] and all(CHI[i] != STAR[i] for i in range(3))
assert len({tuple(row) for row in CHI}) == 4
ALT = ("Four pairs of rows with the columns n = 1 to 12, for the conductors 1, 3, 4 and 12. The upper row of each pair has "
       "crosses in all columns but 1, 5, 7 and 11. The lower row has dots in more columns: in all of them for the conductor "
       "1, in eight for 3, and in six for 4. For the conductor 12 the two rows are equal. The columns that are not prime to 12 "
       "are shaded.")


@figure("t3-anbv-reduction", size=(FULL, 2.7), aspect="auto", alt=ALT)
def reduction(c):
    c.view(-1.2, 16.2, -11.2, 1.5)
    for n in range(1, 13):
        if gcd(n, 12) > 1:
            c.region([(n - 0.42, 0.45), (n + 0.42, 0.45), (n + 0.42, -10.9), (n - 0.42, -10.9)], color="muted", k=0.75)
        c.label((n, 0.95), str(n), pos="center", size="footnotesize", gap=0)
    c.label((0.2, 0.95), "n", pos="center", size="footnotesize", gap=0)
    for i, (r, _) in enumerate(PRIMITIVE):
        top = -0.2 - 2.85 * i
        for row, name, y in ((CHI[i], r"\chi", top), (STAR[i], r"\chi^*", top - 1.1)):
            c.label((0.2, y), name, pos="center", size="footnotesize", gap=0)
            for n, v in enumerate(row, 1):
                if v == 0:
                    for s in (-1, 1):
                        c.segment((n - 0.12, y - 0.2 * s), (n + 0.12, y + 0.2 * s), color="ink", width=0.5)
                else:
                    c.point((n, y), color="series1", r=2.4, hollow=v < 0)
        c.label((12.8, top - 0.55), r"\text{conductor } %d" % r, pos="right", size="footnotesize", gap=0)
