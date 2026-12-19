"""N1, Chapter 2, fig:seq-bounded-sequence. The bound of a convergent sequence, as in the proof.

The sequence a_n = 1 + 6(-1)^n/n tends to 1, with |a_n - 1| = 6/n < 1 exactly when n >= 7. The band from 0 to 2
holds every term from N = 7 on, so those terms have |a_n| <= |L| + 1 = 2. The six terms before N are -5, 4, -1, 2.5,
-0.2 and 2, so M = max(5, 4, 1, 2.5, 0.2, 2, 2) = 5 bounds all terms: the dashed lines at 5 and -5. The method: the
program computes N and M from exact fractions and checks |a_n| <= M up to n = 1000.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def a(n):
    return 1 + Fraction(6 * (-1) ** n, n)


N = next(n for n in range(1, 100) if all(abs(a(m) - 1) < 1 for m in range(n, 1001)))
assert N == 7
assert [a(n) for n in range(1, 7)] == [-5, 4, -1, Fraction(5, 2), Fraction(-1, 5), 2]
M = max([abs(a(n)) for n in range(1, N)] + [Fraction(2)])
assert M == 5 and all(abs(a(n)) <= M for n in range(1, 1001))
NMAX = 24

ALT = ("A plot of points over n = 1 to 24 that jump above and below the height 1 and close in on it. A shaded band "
       "from 0 to 2 holds every point from n = 7 on, marked by a dashed vertical line. Dashed horizontal lines at 5 "
       "and -5 enclose all the points; the first point, -5, touches the lower one.")


@figure("n1-bounded-sequence", size=(FULL, 2.3), aspect="auto", alt=ALT)
def bounded(c):
    c.axes(0, NMAX + 0.5, -5.6, 5.6, xlabel="n", ylabel="a_n", xticks=[1, 5, 10, 15, 20], yticks=[-5, -1, 1, 2, 5],
           xticklabels=["1", "", "10", "15", "20"])
    c.label((5, 0), "5", pos="below right", size="footnotesize", gap=4)
    c.region([(0, 0), (NMAX + 0.5, 0), (NMAX + 0.5, 2), (0, 2)], color="accent")
    for y in (5, -5):
        c.segment((0, y), (NMAX + 0.5, y), color="muted", width=style.CTRL, dash="dashed")
    c.label((NMAX + 0.5, 5), "M", pos="right", color="muted", gap=2)
    c.label((NMAX + 0.5, -5), "-M", pos="right", color="muted", gap=2)
    c.label((NMAX + 0.5, 1), "L \\pm 1", pos="right", color="accent", gap=2, size="footnotesize")
    c.segment((N, -5.6), (N, 5.3), color="ink", width=style.CTRL, dash="dashed")
    c.label((N, 5.3), f"N = {N}", pos="above", size="footnotesize", gap=1)
    for n in range(1, NMAX + 1):
        c.point((n, float(a(n))), r=1.4, color="accent" if n >= N else "ink")
