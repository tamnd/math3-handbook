"""N1, Chapter 2, fig:seq-limit-unique. Why a sequence has at most one limit.

Two candidate limits L = 1 and M = 2, and the bands of half-width epsilon = |L - M|/2 = 0.5 round each. The bands
are open and do not meet. The sequence a_n = 1 + 1/n enters the band round L at n = 3 and stays; from then on no term
lies in the band round M, so M is no limit. The method: the program checks that the open bands are disjoint and
finds the index from which every term (up to n = 500) lies in the lower band.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

L, M = 1, 2
E = Fraction(M - L, 2)
assert L + E <= M - E                     # the open bands (L - E, L + E) and (M - E, M + E) do not meet


def a(n):
    return 1 + Fraction(1, n)


N = next(n for n in range(1, 500) if all(abs(a(m) - L) < E for m in range(n, 501)))
assert N == 3
NMAX = 16

ALT = ("A plot of points over n = 1 to 16 that fall from 2 toward 1. Two shaded horizontal bands, one round the "
       "height 1 and one round the height 2, meet only at the line 1.5, which belongs to neither. From n = 3 on, "
       "marked by a dashed vertical line, every point lies in the lower band, so none lies in the upper band.")


@figure("n1-limit-unique", size=(FULL, 2.0), aspect="auto", alt=ALT)
def limit_unique(c):
    c.axes(0, NMAX + 0.5, 0, 2.7, xlabel="n", ylabel="a_n", xticks=[1, 5, 10, 15], yticks=[1, 1.5, 2])
    c.region([(0, L - E), (NMAX + 0.5, L - E), (NMAX + 0.5, L + E), (0, L + E)], color="accent")
    c.region([(0, M - E), (NMAX + 0.5, M - E), (NMAX + 0.5, M + E), (0, M + E)], color="muted")
    c.segment((0, L), (NMAX + 0.5, L), color="accent", width=style.CTRL, dash="dashed")
    c.segment((0, M), (NMAX + 0.5, M), color="muted", width=style.CTRL, dash="dashed")
    c.label((NMAX + 0.5, L), "L", pos="right", color="accent", gap=2)
    c.label((NMAX + 0.5, M), "M", pos="right", color="muted", gap=2)
    c.segment((N, 0), (N, 2.6), color="ink", width=style.CTRL, dash="dashed")
    c.label((N, 2.6), f"n = {N}", pos="above", size="footnotesize", gap=1)
    for n in range(1, NMAX + 1):
        c.point((n, float(a(n))), r=1.4, color="accent" if n >= N else "ink")
