"""N7, Chapter 5, fig:omap-fourier. The Fourier coefficients of three functions of L^1[-pi, pi], and a null sequence.

For f_1(t) = |t| the cosine coefficients are a_k = 2((-1)^k - 1)/(pi k^2), so |a_k| = 4/(pi k^2) for odd k. For f_2,
the indicator function of [0, pi], the sine coefficients are b_k = (1 - (-1)^k)/(pi k), so 2/(pi k) for odd k. For
f_3(t) = |t|^(-1/2), which is in L^1 but not in L^2, a_k = (2/pi) times the integral of t^(-1/2) cos(kt) over [0, pi],
which is (4/(pi sqrt k)) times the integral of cos(u^2) over [0, sqrt(k pi)]; it is close to sqrt(2/pi)/sqrt(k). The
program computes the last integral by Simpson's rule, and checks the first two formulas by Simpson's rule on [0, pi].
The grey curve is the null sequence 1/log(k + 1). The plotted values are the largest of |a_k| and |b_k| for k <= 40, on a
logarithmic scale.
"""

import math

from mhb.figlib import FULL, figure

KMAX = 40


def simpson(f, a, b, m=4000):
    h = (b - a) / m
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, m))
    return s * h / 3


def c1(k):
    return 4 / (math.pi * k * k) if k % 2 else 0.0


def c2(k):
    return 2 / (math.pi * k) if k % 2 else 0.0


def c3(k):
    return 4 / (math.pi * math.sqrt(k)) * simpson(lambda u: math.cos(u * u), 0, math.sqrt(k * math.pi), 2000)


for k in (1, 2, 3, 6):
    assert abs(abs(simpson(lambda t: t * math.cos(k * t), 0, math.pi) * 2 / math.pi) - c1(k)) < 1e-9
    assert abs(simpson(lambda t: math.sin(k * t), 0, math.pi) / math.pi - c2(k)) < 1e-9
C3 = [c3(k) for k in range(1, KMAX + 1)]
assert abs(C3[KMAX - 1] * math.sqrt(KMAX) - math.sqrt(2 / math.pi)) < 0.08

ALT = ("On a logarithmic scale, dots for the sizes of the Fourier coefficients of three functions, for k from 1 to 40. The coefficients of |t| "
       "drop fastest, like 1/k^2, and those of the indicator of [0, pi] drop like 1/k; both vanish at the even k. The "
       "coefficients of |t|^(-1/2) drop slowly, like 1/sqrt(k). A grey curve shows the null sequence 1/log(k + 1), "
       "which tends to 0 slower than all three.")


L = math.log10


@figure("n7-omap-fourier", size=(3.9, 2.2), aspect="auto", alt=ALT)
def fourier(c):
    c.axes(0, KMAX + 1.5, -3.4, 0.35, xlabel="k", ylabel="", xticks=[1, 10, 20, 30, 40], yticks=[-3, -2, -1, 0],
           yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.8, zero="", origin=(0, -3.4))
    c.function(lambda k: L(1 / math.log(k + 1)), 1, KMAX, n=200, color="muted", width=0.8)
    for k in range(1, KMAX + 1):
        if c1(k):
            c.point((k, L(c1(k))), r=1.3, color="series1")
        if c2(k):
            c.point((k, L(c2(k))), r=1.2, color="series2", hollow=True)
        c.point((k, L(C3[k - 1])), r=1.0, color="series3")
    c.label((KMAX, L(1 / math.log(KMAX + 1))), r"1/\log(k + 1)", pos="right", size="scriptsize", color="muted", gap=3)
    c.label((KMAX, L(C3[KMAX - 1])), "|t|^{-1/2}", pos="right", size="scriptsize", color="series3", gap=3)
    c.label((KMAX - 1, L(c2(KMAX - 1))), r"\mathbb{1}_{[0, \pi]}", pos="right", size="scriptsize", color="series2",
            gap=4)
    c.label((KMAX - 1, L(c1(KMAX - 1))), "|t|", pos="right", size="scriptsize", color="series1", gap=4)
