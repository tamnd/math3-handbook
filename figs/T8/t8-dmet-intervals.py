"""T8, Chapter 11, fig:dmet-intervals. The sets A_q for 3 <= q <= 12, one row for each q, for two functions psi.

Each row is the circle, cut open to [0, 1). The interval round a/q has the radius psi(q)/q. The program checks that the
intervals of one row are disjoint and that their total length is 2 psi(q) phi(q)/q.
"""

from math import gcd, log

from mhb.figlib import figure

PSI = (lambda q: 1 / (q * log(q)), lambda q: 1 / (q * log(q) ** 2))
ROWS = range(3, 13)
SETS = []
for psi in PSI:
    rows = {}
    for q in ROWS:
        cs = [a / q for a in range(1, q) if gcd(a, q) == 1]
        r = psi(q) / q
        assert psi(q) <= 0.5 and cs[0] > r and all(y - x > 2 * r for x, y in zip(cs, cs[1:]))
        rows[q] = [(x - r, x + r) for x in cs]
        assert abs(sum(b - a for a, b in rows[q]) - 2 * psi(q) * len(cs) / q) < 1e-12
    SETS.append(rows)
assert all(SETS[1][q][0][1] - SETS[1][q][0][0] < SETS[0][q][0][1] - SETS[0][q][0][0] for q in ROWS)

ALT = ("Two panels with ten rows each, for q from 3 to 12. In each row short thick bars mark the intervals round the reduced "
       "fractions with the denominator q. The bars get shorter from row to row. In the right panel they are shorter than in "
       "the left one, and in the last rows they are almost points.")


@figure("t8-dmet-intervals", size=(5.2, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.14, 2.24, -13.6, -1.0)
    for shift, rows, name in ((0, SETS[0], r"\psi(q) = \frac1{q\log q}"), (1.2, SETS[1], r"\psi(q) = \frac1{q(\log q)^2}")):
        for q in ROWS:
            c.segment((shift, -q), (shift + 1, -q), color="light", width=0.4)
            for a, b in rows[q]:
                c.polygon([(shift + a, -q - 0.27), (shift + b, -q - 0.27), (shift + b, -q + 0.27), (shift + a, -q + 0.27)],
                          color=None, fill="accent")
        c.label((shift + 0.5, -1.9), name, pos="center", size="footnotesize")
        c.label((shift, -12.4), "0", pos="below", size="footnotesize")
        c.label((shift + 1, -12.4), "1", pos="below", size="footnotesize")
    for q in ROWS:
        c.label((0, -q), f"{q}", pos="left", size="footnotesize")
    c.label((-0.05, -1.9), "q", pos="center", size="footnotesize")
