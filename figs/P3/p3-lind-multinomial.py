"""P3, Chapter 7, fig:lind-multinomial. Pearson's statistic for a fair die against the chi-squared law.

Each experiment rolls a fair die 600 times and forms X^2 = sum_i (O_i - 100)^2 / 100 from the counts O_1, ..., O_6.
The program repeats it 20 000 times with numpy's default generator and the seed 2, and draws a histogram with bins of
width 1 against the density x^{3/2} e^{-x/2} / (2^{5/2} Gamma(5/2)) of chi^2(5). The tail x > 11.0705, which has the
probability 0.05 under chi^2(5), is shaded. The program checks the sample mean against 5 and the sample tail against
0.05, and the tail of chi^2(5) at 11.0705 with its closed form.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

REPS, ROLLS = 20_000, 600
rng = np.random.default_rng(2)
O = rng.multinomial(ROLLS, [1 / 6] * 6, size=REPS)
X2 = ((O - 100) ** 2).sum(axis=1) / 100
CUT = 11.0705


def chi5(x):
    return x**1.5 * math.exp(-x / 2) / (2**2.5 * math.gamma(2.5)) if x > 0 else 0.0


def chi5_tail(x):
    # P(chi^2(5) > x) = 2 (1 - Phi(sqrt x)) + sqrt(2x/pi) e^{-x/2} (1 + x/3)
    r = math.sqrt(x)
    return math.erfc(r / math.sqrt(2)) + math.sqrt(2 * x / math.pi) * math.exp(-x / 2) * (1 + x / 3)


assert abs(chi5_tail(CUT) - 0.05) < 1e-5
assert abs(float(X2.mean()) - 5) < 0.1 and abs(float(np.mean(X2 > CUT)) - 0.05) < 0.005
EDGES = np.arange(0, 21, 1.0)
COUNTS, _ = np.histogram(X2, bins=EDGES)
HEIGHTS = COUNTS / REPS
assert max(abs(h - chi5(m + 0.5)) for h, m in zip(HEIGHTS, EDGES)) < 0.02

ALT = ("One panel over 0 to 20. A histogram rises to its top near 3 and falls slowly to the right, and the dashed "
       "chi-squared density with 5 degrees of freedom follows it. The part of the area under the density beyond "
       "11.07 is shaded.")


@figure("p3-lind-multinomial", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def multinomial(c):
    c.axes(0, 20, 0, 0.17, xlabel="x", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.05, 0.1, 0.15],
           origin=(0, 0), over=0.01)
    for x0, h in zip(EDGES[:-1], HEIGHTS):
        box = [(float(x0), 0), (float(x0), float(h)), (float(x0) + 1, float(h)), (float(x0) + 1, 0)]
        c.region(box, color="series1")
        c.path(box, color="series1", width=0.4)
    tail = [(CUT, 0.0)] + [(x, chi5(x)) for x in np.linspace(CUT, 20, 120)] + [(20.0, 0.0)]
    c.region(tail, color="series2")
    c.function(chi5, 0.01, 20, n=401, color="ink", width=0.8, dash="dashed")
    c.segment((CUT, 0), (CUT, chi5(CUT) + 0.02), color="series2")
    c.label((CUT, chi5(CUT) + 0.02), r"11.07", pos="above", size="footnotesize", color="series2")
