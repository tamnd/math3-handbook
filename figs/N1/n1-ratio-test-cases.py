"""N1, Chapter 4, fig:ser-ratio-cases. The ratios a_(n+1)/a_n for three series, against the level 1.

(a) a_n = n/2^n: the ratios (n + 1)/(2n) tend to 1/2 < 1, and the series converges. (b) a_n = 1/n and a_n = 1/n^2:
the ratios n/(n + 1) and (n/(n + 1))^2 tend to 1 from below; the first series diverges and the second converges, so
the ratio test cannot decide. (c) a_n = 2^n/n^2: the ratios 2n^2/(n + 1)^2 tend to 2 > 1, and the terms grow. The
program computes the ratios in fractions and checks the limits on the last point drawn.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

N = 16
NS = range(1, N + 1)


def ratios(a):
    return [(n, float(a(n + 1) / a(n))) for n in NS]


R1 = ratios(lambda n: Fraction(n, 2 ** n))
R2a = ratios(lambda n: Fraction(1, n))
R2b = ratios(lambda n: Fraction(1, n * n))
R3 = ratios(lambda n: Fraction(2 ** n, n * n))
assert abs(R1[-1][1] - 0.5) < 0.05 and 0.94 < R2a[-1][1] < 1 and 0.88 < R2b[-1][1] < 1 and abs(R3[-1][1] - 2) < 0.25


def panel(c, series, top):
    c.axes(0, N + 0.5, 0, top, xlabel="n", ylabel="", xticks=[0, 5, 10, 15], yticks=[0.5, 1, 1.5, 2][: int(top * 2)])
    c.segment((0, 1), (N + 0.5, 1), color="muted", width=style.CTRL, dash="dashed")
    for pts, color, hollow in series:
        for p in pts:
            c.point(p, color=color, hollow=hollow, r=1.5)


@figure("n1-ratio-test-cases", size=(FULL, 1.9), panels=3, share=True, aspect="auto", alt="Three plots of the ratios of consecutive terms: for n/2^n they tend to one half, for 1/n and 1/n^2 they tend to 1, and for 2^n/n^2 they tend to 2.")
def ratio_cases(a, b, c):
    panel(a, [(R1, "accent", False)], 2.2)
    a.caption = r"$n/2^n$"
    panel(b, [(R2a, "ink", True), (R2b, "accent", False)], 2.2)
    b.caption = r"$1/n$ and $1/n^2$"
    panel(c, [(R3, "accent", False)], 2.2)
    c.caption = r"$2^n/n^2$"
