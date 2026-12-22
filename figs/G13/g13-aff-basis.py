"""G13, Chapter 2, fig:aff-basis. A partition of unity on Spec Z: 1 = 6 + 10 - 15 on the sets D(6), D(10) and D(15).

The program computes the values of the three terms at the primes. A term is 0 exactly outside of its basic open set.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [2, 3, 5, 7, 11, 13]
TERMS = [6, 10, -15]
assert sum(TERMS) == 1
VALUES = {t: [t % p for p in PRIMES] for t in TERMS}
assert all(sum(VALUES[t][i] for t in TERMS) % p == 1 for i, p in enumerate(PRIMES))
assert [p for p in PRIMES if VALUES[6][PRIMES.index(p)] == 0] == [2, 3]
assert [p for p in PRIMES if VALUES[10][PRIMES.index(p)] == 0] == [2, 5]
assert [p for p in PRIMES if VALUES[-15][PRIMES.index(p)] == 0] == [3, 5]
X = [1.3 * i for i in range(len(PRIMES))]

ALT = ("Three copies of the line Spec Z with the primes 2, 3, 5, 7, 11 and 13. In the first copy, D(6), the points 2 and 3 "
       "are missing and drawn hollow. In the second, D(10), 2 and 5 are missing, and in the third, D(15), 3 and 5. Over "
       "each point stands the value of the term 6, 10 or -15 there: 0 at the missing points, and not 0 at the others. A "
       "last row says that the three values at each prime add up to 1.")


@figure("g13-aff-basis", size=(FULL, 2.55), alt=ALT)
def basis(c):
    end = X[-1] + 0.6
    for row, t in enumerate(TERMS):
        y = -1.15 * row
        c.segment((-0.6, y), (end, y), color=tint("accent", 0.35), width=1.6)
        c.label((-0.75, y), f"D({abs(t)})", pos="left", size="small", color="accent")
        c.label((end + 0.7, y), str(t), pos="center", size="small")
        for x, v in zip(X, VALUES[t]):
            c.point((x, y), color="accent" if v else "muted", hollow=v == 0, r=2.0 if v else 2.8)
            c.label((x, y + 0.08), str(v), pos="above", size="footnotesize", color="ink" if v else "muted")
    y = -1.15 * 3
    c.segment((-0.6, y + 0.42), (end + 1.0, y + 0.42), color="muted", width=0.5)
    c.text((-0.75, y), "sum", pos="left", size="small")
    c.label((end + 0.7, y), "1", pos="center", size="small")
    for x, p in zip(X, PRIMES):
        c.label((x, y), "1", pos="center", size="footnotesize")
        c.label((x, y - 0.55), str(p), pos="center", size="footnotesize", color="accent")
    c.text((-0.75, y - 0.55), "prime", pos="left", size="small")
