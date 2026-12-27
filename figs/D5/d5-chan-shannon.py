"""D5, Chapter 1, fig:chan-shannon. Repetition and Hamming codes at p = 0.01 against the capacity 1 - h(0.01).

A point is a code: its rate R and its failure probability on the binary symmetric channel with p = 0.01. The
repetition code of length n = 2m + 1 has R = 1/n and fails when more than m bits flip (prop:chan-repetition). The
Hamming code of length n = 2^r - 1, r = 2, ..., 7, has R = 1 - r/n and fails when two or more bits flip
(ex:chan-fail-small, ex:chan-hamming-family); for r = 2 it is the repetition code of length 3, so two marks meet
there. The figure has no logarithmic axis, so the program plots log10 of the failure probability. The checks assert
the rates and failures of ex:chan-hamming-family and the capacity 0.919.
"""

from math import comb, log2, log10

from mhb.figlib import FULL, figure

P = 0.01
CAP = 1 + P * log2(P) + (1 - P) * log2(1 - P)


def rep(n):
    return sum(comb(n, i) * P**i * (1 - P) ** (n - i) for i in range(n // 2 + 1, n + 1))


def ham(n):
    return 1 - (1 - P) ** n - n * P * (1 - P) ** (n - 1)


REP = [(1 / n, rep(n)) for n in (1, 3, 5, 7)]
HAM = [(1 - r / (2**r - 1), ham(2**r - 1)) for r in range(2, 8)]
assert round(CAP, 3) == 0.919
assert [round(R, 2) for R, _ in HAM] == [0.33, 0.57, 0.73, 0.84, 0.90, 0.94]
assert [float(f"{v:.1g}") for _, v in HAM] == [0.0003, 0.002, 0.01, 0.04, 0.1, 0.4]
assert abs(HAM[0][1] - REP[1][1]) < 1e-15
YMIN = -7
assert all(log10(v) > YMIN for _, v in REP + HAM)

ALT = ("A plot of the failure probability, on a logarithmic scale from 10^-7 to 1, against the rate R from 0 to 1. "
       "Open circles mark the repetition codes of length 7, 5, 3 and 1 at the rates 1/7, 1/5, 1/3 and 1: the lower "
       "the rate, the smaller the failure, from 0.01 at rate 1 down to about 3 in 10^7 at rate 1/7. Dots for the "
       "Hamming codes of length 3 to 127 rise from the lower left to the upper right, from 0.0003 at rate 1/3 to "
       "0.36 at rate 0.94. A dashed vertical line at R = 0.919 marks the capacity.")


@figure("d5-chan-shannon", size=(FULL, 2.6), aspect="auto", alt=ALT)
def shannon(c):
    c.axes(0, 1, YMIN, 0, xlabel="R", ylabel="", origin=(0, YMIN), xticks=[0, 0.2, 0.4, 0.6, 0.8, 1],
           xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"], yticks=list(range(YMIN, 1)),
           yticklabels=[f"10^{{{k}}}" if k else "1" for k in range(YMIN, 1)], grid=True, over=0.05, zero="")
    c.segment((CAP, YMIN), (CAP, 0.3), color="ink", dash="dashed", width=0.8)
    c.label((CAP, 0.3), r"1 - h(0.01)", pos="above", size="footnotesize")
    c.polyline([(R, log10(v)) for R, v in HAM], color="accent", width=0.6, dash="dotted")
    for R, v in REP:
        c.point((R, log10(v)), color="ink", hollow=True, r=2.6)
    for R, v in HAM:
        c.point((R, log10(v)), color="accent", r=2.0)
    c.text((0.55, -5.6), "Hamming codes (dots)", pos="right", size="scriptsize", color="accent")
    c.text((0.55, -6.3), "repetition codes (circles)", pos="right", size="scriptsize")
