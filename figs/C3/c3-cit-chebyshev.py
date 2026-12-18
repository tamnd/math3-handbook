"""C3, Chapter 9, fig:cit-chebyshev. Two polynomials of degree 5 with p(0) = 1 on the interval [1, 9]: the scaled
Chebyshev polynomial T_5((10 - 2 t)/8) / T_5(5/4) and the polynomial (1 - t/5)^5 of five Richardson steps with the
best step 1/5.

The program checks that T_5(5/4) = 16.015625, so the Chebyshev polynomial stays below 1/T_5(5/4) = 0.0624 in
absolute value on [1, 9], against 0.8^5 = 0.328 for Richardson."""

import math

from mhb.figlib import WIDE, figure

A, B, K = 1.0, 9.0, 5
SIG = (B + A) / (B - A)


def T(k, x):
    return math.cos(k * math.acos(x)) if abs(x) <= 1 else math.copysign(1, x) ** k * math.cosh(k * math.acosh(abs(x)))


def cheb(t):
    return T(K, (B + A - 2 * t) / (B - A)) / T(K, SIG)


def rich(t):
    return (1 - t / 5) ** K


assert abs(T(K, SIG) - 16.015625) < 1e-9 and round(1 / T(K, SIG), 4) == 0.0624
ts = [A + (B - A) * i / 2000 for i in range(2001)]
assert abs(max(abs(cheb(t)) for t in ts) - 1 / T(K, SIG)) < 1e-9
assert abs(max(abs(rich(t)) for t in ts) - 0.8**5) < 1e-12 and round(0.8**5, 3) == 0.328
assert abs(cheb(0) - 1) < 1e-12 and rich(0) == 1

ALT = ("Two curves over t from 0 to 9, both equal to 1 at t = 0. The Richardson polynomial (1 - t/5)^5 falls to 0 "
       "at t = 5 and dips to -0.328 at t = 9. The Chebyshev polynomial falls fast and then waves between -0.0624 "
       "and 0.0624 on the shaded interval [1, 9], touching these levels six times.")


@figure("c3-cit-chebyshev", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def chebyshev(c):
    c.axes(0, 9.6, -0.4, 1.05, xlabel="t", ylabel="p(t)", xticks=[0, 1, 5, 9], yticks=[-0.328, 0, 0.328, 1],
           xticklabels=["0", "1", "5", ""], yticklabels=["-0.328", "0", "0.328", "1"], origin=(0, 0), zero="",
           grid=False, over=0.03)
    c.region([(A, -0.0624), (B, -0.0624), (B, 0.0624), (A, 0.0624)], color="accent")
    xs = [9 * i / 600 for i in range(601)]
    c.polyline([(x, rich(x)) for x in xs], color="ink", width=0.9)
    c.polyline([(x, cheb(x)) for x in xs], color="accent", width=1.1)
    c.label((9, 0), "9", pos="below right", size="footnotesize", gap=2.6)
    c.label((5.5, 0.45), r"\text{Richardson: } (1 - t/5)^5", pos="right", size="footnotesize", gap=0)
    c.label((5.5, 0.75), r"\text{Chebyshev: } T_5\bigl(\tfrac{10 - 2t}{8}\bigr) / T_5(\tfrac{5}{4})", pos="right",
            size="footnotesize", color="accent", gap=0)
