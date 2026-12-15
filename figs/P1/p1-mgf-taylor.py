"""P1, Chapter 11, fig:clt-mgf-taylor. The logarithm of the mgf of a standardized sum, approaching t^2 / 2.

Panel (a): Z_n = (X_1 + ... + X_n) / sqrt(n) for independent signs X_i = +1 or -1 with probability 1/2. Its mgf is
cosh(t / sqrt(n))^n, so ln M_n(t) = n ln cosh(t / sqrt(n)); n = 1, 4, 16. Panel (b): Z_n = (S_n - n) / sqrt(n) for a sum
of n exponential variables with the mean 1, with ln M_n(t) = -t sqrt(n) - n ln(1 - t / sqrt(n)) for t < sqrt(n);
n = 4, 16, 64. The dashed curve is t^2 / 2, the logarithm of the mgf of the standard normal law. The program checks
the values of the caption: at t = 2 in (a), 1.325, 1.735 and 1.922 against 2; at t = 1.5 in (b), 2.545, 1.520 and
1.289 against 1.125.
"""

import math

from mhb.figlib import FULL, figure, style


def coin(n):
    return lambda t: n * math.log(math.cosh(t / math.sqrt(n)))


def expo(n):
    return lambda t: -t * math.sqrt(n) - n * math.log(1 - t / math.sqrt(n))


for n, v in zip((1, 4, 16), (1.325, 1.735, 1.922)):
    assert abs(coin(n)(2) - v) < 1e-3
for n, v in zip((4, 16, 64), (2.545, 1.520, 1.289)):
    assert abs(expo(n)(1.5) - v) < 1e-3


def half(t):
    return t * t / 2


ALT = ("Two panels with a dashed parabola. (a) Three symmetric curves below the parabola for t from -3 to 3, flatter "
       "for n = 1 and closer to the parabola for n = 16. (b) Three curves for t from -2 to 1.8 that rise above the "
       "parabola on the right and fall below it on the left; the one for n = 64 is closest to the parabola.")


@figure("p1-mgf-taylor", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def mgf_taylor(a, b):
    a.axes(-3, 3, 0, 4.6, xlabel="t", ylabel="", xticks=[-2, 2], yticks=[2, 4], origin=(0, 0), over=0.2)
    a.function(half, -3, 3, color="ink", width=style.CONSTR, dash="dashed")
    for i, n in enumerate((1, 4, 16)):
        a.function(coin(n), -3, 3, color=f"series{i + 1}", width=style.VECTOR)
        a.label((0.35, 4.3 - 0.45 * i), f"n = {n}", pos="right", size="scriptsize", color=f"series{i + 1}")
    a.label((2.3, half(2.3)), r"t^2/2", pos="left", size="scriptsize")
    a.caption = r"signs $\pm 1$"
    b.axes(-2, 2, 0, 3.2, xlabel="t", ylabel="", xticks=[-1, 1], yticks=[1, 2, 3], origin=(0, 0), over=0.15)
    b.function(half, -2, 2, color="ink", width=style.CONSTR, dash="dashed")
    for i, n in enumerate((4, 16, 64)):
        top = min(2.0, math.sqrt(n) - 0.2)
        b.function(expo(n), -2, top, ymax=3.2, color=f"series{i + 1}", width=style.VECTOR)
        b.label((-1.95, 3.0 - 0.32 * i), f"n = {n}", pos="right", size="scriptsize", color=f"series{i + 1}")
    b.caption = "exponential"
