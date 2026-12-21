"""D4, Chapter 10, fig:dsc-random. The largest set sum of random colorings against the bound of thm:dsc-random.

For n = 10, 20, ..., 200 the program draws one system of n sets on n points, each pair (set, point) an incidence with
probability 1/2, and then 20 uniform random colorings, all from one numpy generator default_rng(1) in the order of n.
For each coloring x it computes the discrepancy max_i |x(S_i)|. The dots are the mean of the 20 values and the least
of them; the curve is sqrt(2 n ln(2n)), the bound of thm:dsc-random for n sets. The program checks that every one of
the 400 values is at most the bound, and the numbers at n = 200 that the caption gives.
"""

from math import log, sqrt

import numpy as np

from mhb.figlib import FULL, figure

NS = list(range(10, 201, 10))
RUNS = 20
rng = np.random.default_rng(1)
MEAN, LEAST, ALLOK = [], [], True
for n in NS:
    a = (rng.random((n, n)) < 0.5).astype(int)
    x = rng.choice([-1, 1], size=(RUNS, n))
    disc = np.abs(a @ x.T).max(axis=0)
    ALLOK = ALLOK and bool((disc <= sqrt(2 * n * log(2 * n))).all())
    MEAN.append(float(disc.mean()))
    LEAST.append(int(disc.min()))


def bound(n):
    return sqrt(2 * n * log(2 * n))


assert ALLOK
assert 48.9 < bound(200) < 49.0
assert abs(MEAN[-1] - 24.85) < 1e-9 and LEAST[-1] == 17, (MEAN[-1], LEAST[-1])

ALT = ("A plot against the number n of sets and points, from 10 to 200, with the vertical axis from 0 to 50. A rising "
       "curve shows the bound square root of 2 n ln 2n, which reaches about 49 at n = 200. Two rows of dots lie "
       "below it: the mean over 20 random colorings of the largest set sum, which reaches about 25, and the least "
       "of the 20 values, a little lower.")


@figure("d4-dsc-random", size=(FULL, 2.3), aspect="auto", alt=ALT)
def random_colorings(c):
    c.axes(0, 205, 0, 52, xlabel="n", ylabel="", xticks=[0, 50, 100, 150, 200], yticks=[0, 10, 20, 30, 40, 50])
    c.curve([(t, bound(t)) for t in np.linspace(2, 200, 120)], color="series1")
    for n, m, s in zip(NS, MEAN, LEAST):
        c.point((n, m), color="series2", r=2.0)
        c.point((n, s), color="series3", r=1.6, hollow=True)
    c.label((150, bound(150)), r"\sqrt{2n \ln (2n)}", pos="above left", size="footnotesize", color="series1")
    c.text((120, MEAN[11] + 2), "mean of 20", pos="above left", size="footnotesize", color="series2")
    c.text((150, LEAST[14] - 2), "least of 20", pos="below right", size="footnotesize", color="series3")
