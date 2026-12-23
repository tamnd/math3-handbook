"""T5, Chapter 10, fig:lpos-lang. The number of unknowns and the sum of the degrees in the proof of Lang's theorem for
d = 2 and m = 5.

The first 2N + m coefficients of f(x) must be 0, so there are 2N + 5 equations of degree 2.
"""

from mhb.figlib import FULL, figure

D, M, LAST = 2, 5, 10
DEGREES = [D * (D * n + M) for n in range(LAST + 1)]
FIVE = [5 * (n + 1) for n in range(LAST + 1)]
FOUR = [4 * (n + 1) for n in range(LAST + 1)]
assert next(n for n in range(LAST + 1) if FIVE[n] > DEGREES[n]) == 6 and FIVE[5] == DEGREES[5]
assert all(four < degree for four, degree in zip(FOUR, DEGREES))

ALT = ("A graph over N from 0 to 10. A full line rises from 10 to 50. Dots for five variables rise from 5 to 55, touch the "
       "line at N = 5 and lie above it from N = 6 on. Open dots for four variables rise from 4 to 44 and stay 6 below "
       "the line.")


@figure("t5-lpos-lang", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.9, 13.2, -7.0, 59.0)
    for y in range(10, 60, 10):
        c.segment((0, y), (10.4, y), color="light", width=0.5)
        c.label((-0.15, y), str(y), pos="left", size="scriptsize", color="muted", gap=0)
    c.arrow((0, 0), (11.0, 0), color="ink")
    c.arrow((0, 0), (0, 58.5), color="ink")
    for n in range(0, LAST + 1, 2):
        c.tick((n, 0))
        c.label((n, -3.6), str(n), pos="center", size="scriptsize", color="muted", gap=0)
    c.label((11.2, 0), "N", pos="right", size="footnotesize", gap=0)
    c.segment((0, DEGREES[0]), (LAST, DEGREES[-1]), color="ink", width=1.1)
    for n in range(LAST + 1):
        c.point((n, FIVE[n]), color="accent", r=1.9)
        c.point((n, FOUR[n]), color="accent", hollow=True, r=1.9)
    c.label((10.4, 56.0), "5(N+1)", pos="right", size="scriptsize", color="accent", gap=0)
    c.label((10.4, 50.0), "2(2N+5)", pos="right", size="scriptsize", gap=0)
    c.label((10.4, 43.6), "4(N+1)", pos="right", size="scriptsize", color="accent", gap=0)
