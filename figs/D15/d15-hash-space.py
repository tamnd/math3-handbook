"""D15, Chapter 3, fig:hash-space. Bits per key against the false positive rate eps, from 10^-1 to 10^-6: a Bloom
filter with the best k needs log2(1/eps)/ln 2 bits per key (prop:hash-bloom-best), and every structure needs about
log2(1/eps) bits per key when the universe is large (prop:hash-space-lower). The dashed curve is the exact bound of
prop:hash-space-lower per key, log2(u/(n + eps (u - n))), for u = 2^32 and n = 10^6.

The program checks 1/ln 2 = 1.4427, the values 9.585 and 6.644 at eps = 0.01, the value 6.61 of the dashed curve at
eps = 0.01, and that the dashed curve stays below the line log2(1/eps).
"""

import math

from mhb.figlib import figure, style

U, N = 2.0 ** 32, 1e6


def bloom(t):
    return t * math.log2(10) / math.log(2)


def lower(t):
    return t * math.log2(10)


def exact(t):
    e = 10.0 ** (-t)
    return math.log2(U / (N + e * (U - N)))


assert abs(1 / math.log(2) - 1.4427) < 5e-5
assert abs(bloom(2) - 9.585) < 5e-4 and abs(lower(2) - 6.644) < 5e-4 and abs(exact(2) - 6.61) < 5e-3
TS = [1 + 5 * i / 200 for i in range(201)]
assert all(exact(t) < lower(t) for t in TS)

ALT = ("A plot of bits per key against the false positive rate, from 0.1 on the left to 0.000001 on the right, with "
       "a log scale. The solid line of the Bloom filter rises from about 4.8 to about 28.8 bits. The solid line "
       "below it, log2 of 1 over eps, rises from about 3.3 to about 19.9 bits. A dashed curve follows the lower "
       "line for large rates and bends away below it to the right, ending near 12 bits.")


@figure("d15-hash-space", size=(4.25, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0.8, 6.3, 0, 30, xlabel=r"\varepsilon", ylabel="", xticks=[1, 2, 3, 4, 5, 6],
           xticklabels=["10^{-1}", "10^{-2}", "10^{-3}", "10^{-4}", "10^{-5}", "10^{-6}"],
           yticks=[0, 10, 20, 30], yticklabels=["0", "10", "20", "30"], over=0.2, origin=(0.8, 0), zero="")
    c.curve([(t, bloom(t)) for t in TS], color="series1", width=style.CURVE)
    c.curve([(t, lower(t)) for t in TS], color="series2", width=style.CURVE)
    c.curve([(t, exact(t)) for t in TS], color="ink", width=style.VECTOR, dash="dashed")
    c.label((4.6, bloom(4.6)), r"\log_2(1/\varepsilon)/\ln 2", pos="above left", size="footnotesize", gap=2)
    c.label((5.0, lower(5.0)), r"\log_2(1/\varepsilon)", pos="above left", size="footnotesize", gap=2)
    c.label((5.6, exact(5.6)), r"u=2^{32},\ n=10^6", pos="below", size="footnotesize", gap=3)
