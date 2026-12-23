"""T3, Chapter 11, fig:anbv-mean-terms. The three terms x, x^(5/6) Q and x^(1/2) Q^2 for x = 10^6, both axes logarithmic.

The dots are the sums of the table of Section 11.3, which the Go package examples/T3/average computes, with psi(10^6)
added for the character modulo 1. The program checks the two crossings and that each dot lies below the sum of the terms."""

from math import log10

from _anbv import prime_powers
from mhb.figlib import FULL, figure

TERMS = [lambda u: 6.0, lambda u: 5.0 + u, lambda u: 3.0 + 2 * u]
assert TERMS[0](1) == TERMS[1](1) and TERMS[1](2) == TERMS[2](2)
PSI = float(prime_powers(10 ** 6)[1].sum())
assert abs(PSI - 999586.597) < 1e-2
DOTS = [(log10(Q), log10(PSI + s)) for Q, s in ((10, 10078.41), (30, 170346.99), (100, 2752863.97), (1000, 430173016.54))]
assert all(10 ** v < sum(10 ** f(u) for f in TERMS) for u, v in DOTS)
print(DOTS)
ALT = ("Logarithmic axes, Q from 1 to 1000 and sums from a hundred thousand to a billion. The solid line x is horizontal. The dashed line "
       "crosses it at Q = 10, and the steeper dotted line crosses the dashed one at Q = 100 and ends at a billion. Four dots lie "
       "near the solid line for Q = 10 and 30, and below the highest line for Q = 100 and 1000.")


@figure("t3-anbv-mean-terms", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def terms(c):
    c.axes(0, 3, 5, 9.3, xlabel="Q", ylabel="", xticks=[0, 1, 2, 3], xticklabels=["1", "10", "100", "1000"], yticks=[5, 6, 7, 8, 9],
           yticklabels=["10^{%d}" % k for k in (5, 6, 7, 8, 9)], origin=(0, 5), over=0.12, zero="")
    c.curve([(0, 6), (3, 6)], color="series1", width=1.2)
    c.curve([(0, 5), (3, 8)], color="series2", dash="dashed", width=1.2)
    c.curve([(1, 5), (3, 9)], color="series3", dash="dotted", width=1.6)
    for p in DOTS:
        c.point(p, color="ink", r=2.0)
    c.label((2.6, 6), "x", pos="below", size="small", color="series1")
    c.label((0.5, 5.5), "x^{5/6} Q", pos="below right", size="small", color="series2", gap=3)
    c.label((2.6, 8.2), "x^{1/2} Q^2", pos="above left", size="small", color="series3")
