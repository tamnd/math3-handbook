"""P1, Chapter 9, fig:gf-mgf-infinite. Laws without an mgf near 0.

Panel (a): e^{tx} f(x) for t = 0.5 with the standard normal density (a bump with the finite area e^{1/8}) and with
the standard Cauchy density (unbounded as x grows). Panel (b): the lognormal density f and the density
g(x) = f(x)(1 + sin(2 pi log x)). The program checks the area of the normal integrand, the growth of the Cauchy
integrand, and that g has the same moments of the orders 0 to 3 as f, by numerical integration in y = log x.
"""

import math

from mhb.figlib import FULL, figure, style

T = 0.5


def normal_int(x):
    return math.exp(T * x - x * x / 2) / math.sqrt(2 * math.pi)


def cauchy_int(x):
    return math.exp(T * x) / (math.pi * (1 + x * x))


dx = 1e-3
area = sum(normal_int(-20 + (k + 0.5) * dx) * dx for k in range(40000))
assert abs(area - math.exp(T * T / 2)) < 1e-6
assert cauchy_int(20) > 10 and cauchy_int(13) > cauchy_int(10) > cauchy_int(8)


def f(x):
    return math.exp(-math.log(x) ** 2 / 2) / (x * math.sqrt(2 * math.pi))


def g(x):
    return f(x) * (1 + math.sin(2 * math.pi * math.log(x)))


def moment(dens, n):
    # x = e^y, dx = e^y dy
    dy = 1e-3
    s = 0.0
    for k in range(30000):
        y = -15 + (k + 0.5) * dy
        x = math.exp(y)
        s += x ** n * dens(x) * x * dy
    return s


for n in range(4):
    mf, mg = moment(f, n), moment(g, n)
    assert abs(mf - math.exp(n * n / 2)) < 1e-6 * math.exp(n * n / 2)
    assert abs(mg - mf) < 1e-6 * mf

ALT = ("Two panels. (a) Two curves over x from minus 4 to 13: a low bump near 0, and a curve with a bump of its own "
       "near 0 that falls to about 0.15 and then climbs steeply on the right. (b) A smooth skewed density on the "
       "positive axis with a peak near 0.37, and a wavy density that swings above and below it, touching 0 several "
       "times.")


@figure("p1-mgf-infinite", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def mgf_infinite(a, b):
    a.axes(-4, 13.6, 0, 1.5, xlabel="x", ylabel="", xticks=[-3, 3, 6, 9, 12], yticks=[0.5, 1], origin=(0, 0))
    a.function(normal_int, -4, 13.5, color="muted", width=style.VECTOR)
    a.function(cauchy_int, -4, 13.5, ymax=1.45, color="accent", width=style.CURVE)
    a.label((1.6, normal_int(1.6)), r"\text{normal}", pos="above right", size="scriptsize", color="muted")
    a.label((12.6, cauchy_int(12.6)), r"\text{Cauchy}", pos="left", size="scriptsize", color="accent")
    a.caption = r"$e^{x/2} f(x)$"
    b.axes(0, 4.2, 0, 1.35, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], origin=(0, 0))
    b.function(g, 0.005, 4, n=900, color="accent", width=style.CURVE)
    b.function(f, 0.005, 4, n=400, color="ink", width=style.VECTOR)
    b.label((1.9, f(1.9)), "f", pos="above right", size="scriptsize")
    b.label((0.62, g(0.62)), r"g", pos="above right", size="scriptsize", color="accent")
    b.caption = "two laws with the same moments"
