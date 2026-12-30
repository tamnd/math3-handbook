"""D15, Chapter 6, fig:skch-space. Bits of memory against the number n = 2^8, ..., 2^40 of possible items, for
streams of length N = 2^32, on logarithmic axes.

- The exact table: 33 n bits, since a count up to 2^32 needs 33 bits.
- The lower bound of prop:skch-deterministic-lower, part 2: (1 - H(1/4)) floor(n/2) bits (dashed).
- The AMS sketch of thm:skch-ams with eps = 0.1 and delta = 0.01: g = 37 means of c = 1600 copies, each with a
  seed of 4u bits, u = log2 n, and a counter of 1 + 33 bits.
- Count-Min with eps = 0.1 and delta = 0.01: d = 5 rows of w = 28 counters of 33 bits, and a pair (a, b) for each
  row modulo a prime p with n < p <= 2n, which has log2 n + 1 bits when n is a power of 2.
- Misra-Gries with k = 9 pairs of log2 n + 33 bits.

The program checks the values 9590400, 4950 and 585 at n = 2^32, the sizes g, c, w, d and k, and the numbers
H(1/4) = 0.811278.
"""

import math

from mhb.figlib import figure, style

LOGN = 33  # ceil(log2(N + 1)) for N = 2^32
H14 = -0.25 * math.log2(0.25) - 0.75 * math.log2(0.75)
assert f"{H14:.6f}" == "0.811278"
G = math.ceil(8 * math.log(100))
G += 1 - G % 2
C = 1600
W, D, K = math.ceil(math.e / 0.1), math.ceil(math.log(100)), 9
assert (G, W, D) == (37, 28, 5) and C == round(16 / 0.1 ** 2) and K == math.ceil(1 / 0.1) - 1


def exact(k):
    return 33 * 2.0 ** k


def lower(k):
    return (1 - H14) * (2 ** k // 2)


def ams(k):
    return G * C * (4 * k + 1 + LOGN)


def cm(k):
    return D * (W * LOGN + 2 * (k + 1))


def mg(k):
    return K * (k + LOGN)


assert ams(32) == 9590400 and cm(32) == 4950 and mg(32) == 585
KS = list(range(8, 41))
assert min(k for k in KS if exact(k) > ams(k)) == 18 and min(k for k in KS if lower(k) > ams(k)) == 27
CURVES = [("exact table", exact, "ink", "solid"), ("lower bound", lower, "ink", "dashed"),
          ("AMS", ams, "series1", "solid"), ("Count-Min", cm, "series2", "solid"),
          ("Misra-Gries", mg, "series3", "solid")]

ALT = ("A plot of bits against n from 2 to the 8 to 2 to the 40, both axes logarithmic, bits from 10 to 10 to the "
       "14. The exact table is a steep straight line from about 10 to the 4 to above 10 to the 13. The dashed "
       "lower bound is a parallel line about two and a half decades lower. The AMS sketch is nearly flat near "
       "10 to the 7, Count-Min is nearly flat near 5000 bits, and Misra-Gries is nearly flat between about 370 and "
       "660 bits. The steep lines cross the AMS line between 2 to the 17 and 2 to the 18, and between 2 to the 26 and 2 to the 27.")


@figure("d15-skch-space", size=(4.25, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.axes(8, 40, 1, 14, xlabel="n", ylabel="", xticks=[10, 20, 30, 40],
           xticklabels=["2^{10}", "2^{20}", "2^{30}", "2^{40}"], yticks=[2, 4, 6, 8, 10, 12, 14],
           yticklabels=["10^{2}", "10^{4}", "10^{6}", "10^{8}", "10^{10}", "10^{12}", "10^{14}"], over=0.6,
           origin=(8, 1), zero="")
    for name, fn, col, dash in CURVES:
        c.curve([(k, math.log10(fn(k))) for k in KS], color=col, width=style.CURVE, dash=dash)
    c.label((30, math.log10(exact(30))), r"\text{exact table}", pos="left", size="footnotesize", gap=13)
    c.label((35, math.log10(lower(35))), r"\text{lower bound}", pos="below right", size="footnotesize", gap=2)
    c.label((40, math.log10(ams(40))), r"\text{AMS}", pos="above left", size="footnotesize", gap=2)
    c.label((40, math.log10(cm(40))), r"\text{Count-Min}", pos="above left", size="footnotesize", gap=2)
    c.label((40, math.log10(mg(40))), r"\text{Misra-Gries}", pos="below left", size="footnotesize", gap=2)
