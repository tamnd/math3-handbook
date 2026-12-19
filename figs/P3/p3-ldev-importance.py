"""P3, Chapter 8, fig:ldev-importance. Importance sampling of p = P(S_n >= 0.6n) for a fair coin, with N = 10^4 runs.

For n = 10, 20, ..., 1000 the program computes p exactly in logarithms, the plain relative error sqrt((1 - p)/(Np)),
and the bound b = sqrt((e^{-n I}/p - 1)/N) of the proposition, with I = I(0.6). It then draws N tilted samples
S ~ Binomial(n, 0.6) (numpy seed 3), forms the records W 1{S >= 0.6n} with W = (5/6)^S (5/4)^(n - S), and records the
estimate and its estimated relative error. Panel (a) draws the three errors on a log10 scale, and panel (b) draws
estimate / p with the band 1 +- 2b. The program checks the values of the table in the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 10_000
X = 0.6
I = X * math.log(2 * X) + (1 - X) * math.log(2 * (1 - X))


def log_tail(n):
    k0 = math.ceil(X * n - 1e-9)
    logs = [math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) - n * math.log(2) for j in range(k0, n + 1)]
    top = max(logs)
    return top + math.log(sum(math.exp(v - top) for v in logs))


def ratio(n):
    return math.exp(-n * I - log_tail(n))


def plain(n):
    p = math.exp(log_tail(n))
    return math.sqrt((1 - p) / (N * p))


def bound(n):
    return math.sqrt((ratio(n) - 1) / N)


for n, r, b, pl in ((100, 4.694, 0.0192, 0.058), (500, 9.49, 0.0291, 4.7), (1000, 13.19, 0.0349, 856)):
    assert abs(ratio(n) / r - 1) < 1e-3 and abs(bound(n) / b - 1) < 3e-3 and abs(plain(n) / pl - 1) < 1e-2

rng = np.random.default_rng(3)
NS = list(range(10, 1001, 10))
EST, ERR = [], []
for n in NS:
    s = rng.binomial(n, X, size=N)
    rec = np.where(s >= math.ceil(X * n - 1e-9), np.exp(s * math.log(5 / 6) + (n - s) * math.log(5 / 4)), 0.0)
    p = math.exp(log_tail(n))
    EST.append(rec.mean() / p)
    ERR.append(rec.std() / math.sqrt(N) / rec.mean())
assert all(e < 1.1 * bound(n) for n, e in zip(NS, ERR))
assert sum(abs(e - 1) < 2 * bound(n) for n, e in zip(NS, EST)) >= 0.9 * len(NS)

ALT = ("Two panels. (a) On a log scale, a dashed curve for plain sampling rises from about 0.01 at n = 10 to about "
       "1000 at n = 1000, while a solid curve for the bound of the tilted method stays between 0.01 and 0.04, with "
       "dots just below it. (b) Dots that scatter around 1 inside a shaded band that widens slowly from about "
       "1 +- 0.02 to 1 +- 0.07.")


@figure("p3-ldev-importance", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def importance(a, b):
    a.axes(0, 1040, -2.3, 3.2, xlabel="n", ylabel="", xticks=[250, 500, 750, 1000], yticks=[-2, -1, 0, 1, 2, 3],
           yticklabels=["0.01", "0.1", "1", "10", "100", "1000"], origin=(0, -2.3), over=0.0)
    a.curve([(n, math.log10(plain(n))) for n in NS], color="series2", width=0.9, dash="dashed")
    a.curve([(n, math.log10(bound(n))) for n in NS], color="series1", width=0.9)
    for n, e in zip(NS, ERR):
        a.point((n, math.log10(e)), color="series1", r=1.0)
    a.label((700, math.log10(plain(700))), r"\text{plain}", pos="above left", size="footnotesize", color="series2")
    a.label((700, math.log10(bound(700))), r"\text{tilted}", pos="above", size="footnotesize", color="series1")
    a.caption = r"the relative error"
    b.axes(0, 1040, 0.9, 1.1, xlabel="n", ylabel="", xticks=[250, 500, 750, 1000], yticks=[0.9, 0.95, 1, 1.05, 1.1],
           origin=(0, 0.9), over=0.0)
    band = [(n, 1 + 2 * bound(n)) for n in NS] + [(n, 1 - 2 * bound(n)) for n in reversed(NS)]
    b.region(band, color="series1")
    b.segment((0, 1), (1000, 1), color="muted", width=0.5)
    for n, e in zip(NS, EST):
        b.point((n, e), color="series1", r=1.0)
    b.caption = r"the estimate divided by $p$"
