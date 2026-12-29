"""D15, Chapter 3, fig:hash-bloom-rate. The approximate false positive rate (1 - e^(-k/c))^k of a Bloom filter
against the number k of hash values, for c = m/n = 8 and c = 10, as log10 values, with dots at the integers and the
least value (2^(-ln 2))^c at k* = c ln 2 as a thin horizontal line.

The program checks the values of ex:hash-bloom-numbers: for c = 8 the rates 0.02168 (k = 5) and 0.02158 (k = 6),
against 0.02142 at k* = 5.545; for c = 10 the rates 0.00844 (k = 6) and 0.00819 (k = 7), against 0.00819 at
k* = 6.931; and that the best integers are 6 and 7.
"""

import math

from mhb.figlib import figure, style


def rate(c, k):
    return (1 - math.exp(-k / c)) ** k


def r5(x):
    return float(f"{x:.4g}")


assert r5(rate(8, 5)) == 0.02168 and r5(rate(8, 6)) == 0.02158 and r5(2 ** (-8 * math.log(2))) == 0.02142
assert r5(rate(10, 6)) == 0.008436 and r5(rate(10, 7)) == 0.008194 and r5(2 ** (-10 * math.log(2))) == 0.008193
assert min(range(1, 21), key=lambda k: rate(8, k)) == 6 and min(range(1, 21), key=lambda k: rate(10, k)) == 7
assert abs(2 ** (-math.log(2)) - 0.6185) < 5e-5

ALT = ("A plot of log10 of the false positive rate against k from 1 to 14. Two curves fall and then rise, each "
       "with dots at the integers. The solid curve for m over n equal to 8 has its lowest point near k equal to "
       "5.5, at about 0.021. The dashed curve for m over n equal to 10 lies below it and has its lowest point near "
       "k equal to 6.9, at about 0.0082. Thin horizontal lines mark the two least values.")

YT = [0.01, 0.02, 0.05, 0.1]
KS = [1 + 13 * i / 260 for i in range(261)]


@figure("d15-hash-bloom-rate", size=(4.25, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 14.5, -2.25, -0.85, xlabel="k", ylabel="", xticks=[1, 2, 4, 6, 8, 10, 12, 14],
           xticklabels=["1", "2", "4", "6", "8", "10", "12", "14"], yticks=[math.log10(v) for v in YT],
           yticklabels=[str(v) for v in YT], over=0.05, origin=(0, -2.25), zero="")
    for cc, col, dash, name in ((8, "series1", "solid", "m/n=8"), (10, "series2", "dashed", "m/n=10")):
        best = math.log10(2 ** (-cc * math.log(2)))
        c.segment((0, best), (14, best), color="light", width=style.CTRL)
        c.curve([(k, math.log10(rate(cc, k))) for k in KS], color=col, width=style.CURVE, dash=dash)
        for k in range(1, 15):
            c.point((k, math.log10(rate(cc, k))), color=col, r=1.3)
        c.label((13.2, math.log10(rate(cc, 13.2))), name, pos="above left", size="footnotesize", gap=2)
