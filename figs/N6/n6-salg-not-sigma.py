"""N6, Chapter 2, fig:salg-not-sigma. Finite unions of intervals are not closed under countable unions.

The algebra of finite unions of intervals (a, b] in (0, 1]. The sets E_k = (1/(2k+1), 1/(2k)] are in it. The rows
show the unions of E_1, ..., E_n for n = 1, 2, 3 and 6; each is a finite union of n intervals. The bottom row is
the union of all E_k, which has infinitely many pieces piling up at 0 and so is not a finite union of intervals.

The program checks that the intervals are disjoint and lie in (0, 1].
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def piece(k):
    return Fraction(1, 2 * k + 1), Fraction(1, 2 * k)


ROWS = [1, 2, 3, 6, 60]
PIECES = [piece(k) for k in range(1, 61)]
assert all(0 < lo < hi <= 1 for lo, hi in PIECES)
assert all(PIECES[i][0] >= PIECES[i + 1][1] for i in range(len(PIECES) - 1))
H = 0.3
ALT = ("Five number lines from 0 to 1 stacked above each other. The top line has one marked interval from 1/3 to "
       "1/2, the next two, then three, then six intervals that get shorter toward 0. The bottom line has "
       "infinitely many such intervals piling up at 0.")


@figure("n6-salg-not-sigma", size=(FULL * 0.85, 2.0), aspect="auto", alt=ALT)
def not_sigma(c):
    for i, n in enumerate(ROWS):
        y = -H * i
        c.segment((0, y), (1, y), color="muted", width=0.4)
        for lo, hi in PIECES[:n]:
            c.segment((float(lo), y), (float(hi), y), color="accent", width=2.4)
        name = r"\bigcup_{k \le %d} E_k" % n if n < 60 else r"\bigcup_{k} E_k"
        c.label((1.04, y), name, pos="right", size="footnotesize")
    y = -H * (len(ROWS) - 1) - 0.12
    for x, t in [(0, "0"), (1 / 3, r"\tfrac13"), (0.5, r"\tfrac12"), (1, "1")]:
        c.tick((x, y + 0.12), length=3)
        c.label((x, y), t, pos="below", size="footnotesize", gap=1)
