"""N1, Chapter 3, fig:cpl-monotone-bounded. An increasing bounded sequence closes in on its supremum.

The sequence a_n = 2n/(n + 1), that is 1, 4/3, 3/2, 8/5 and so on, increases and stays below its supremum s = 2
(the dashed line). For eps = 1/4 the shaded band from s - eps to s holds a_N for N = 8, the first term above 7/4;
since the sequence increases, every later term lies in the band too. The method: the program checks with exact
fractions that the sequence increases, that 2 is an upper bound, and that N = 8 is the first index above s - eps.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def a(n):
    return Fraction(2 * n, n + 1)


S, EPS = Fraction(2), Fraction(1, 4)
assert all(a(n) < a(n + 1) < S for n in range(1, 2000))
N = next(n for n in range(1, 100) if a(n) > S - EPS)
assert N == 8 and a(7) == Fraction(7, 4)
NMAX = 24

ALT = ("A plot of points over n = 1 to 24 that rise from 1 toward a dashed horizontal line at height 2, marked s. "
       "A shaded band lies between heights 1.75 and 2. A dashed vertical line at n = 8 marks the first point inside "
       "the band; all later points are inside it too.")


@figure("n1-monotone-bounded", size=(FULL, 2.1), aspect="auto", alt=ALT)
def monotone(c):
    c.axes(0, NMAX + 0.5, 0.8, 2.3, xlabel="n", ylabel="a_n", xticks=[1, 5, 10, 15, 20], yticks=[1, 1.75, 2],
           yticklabels=["1", "s - \\varepsilon", ""], origin=(0, 0.8), zero="")
    c.region([(0, float(S - EPS)), (NMAX + 0.5, float(S - EPS)), (NMAX + 0.5, 2), (0, 2)], color="accent")
    c.segment((0, 2), (NMAX + 0.5, 2), color="accent", width=style.CTRL, dash="dashed")
    c.label((NMAX + 0.5, 2), "s = \\sup a_n", pos="right", color="accent", gap=2, size="footnotesize")
    c.segment((N, 0.8), (N, 2.15), color="ink", width=style.CTRL, dash="dashed")
    c.label((N, 2.15), f"N = {N}", pos="above", size="footnotesize", gap=1)
    for n in range(1, NMAX + 1):
        c.point((n, float(a(n))), r=1.4, color="accent" if n >= N else "ink")
