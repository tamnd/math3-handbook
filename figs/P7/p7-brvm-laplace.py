"""P7, Chapter 11, fig:brvm-laplace. The likelihood p^k (1 - p)^(n - k) divided by its largest value, and the normal curve with the same
top and the same second derivative of the logarithm, for 3 of 10 and 36 of 100. The program computes the quotient of the areas.
"""

import math

from mhb.figlib import FULL, figure


def likelihood(n, k):
    p = k / n
    return lambda t: math.exp(k * math.log(t / p) + (n - k) * math.log((1 - t) / (1 - p))) if 0 < t < 1 else 0.0


def curve(n, k):
    p = k / n
    return lambda t: math.exp(-n * (t - p) ** 2 / (2 * p * (1 - p)))


for n, k, want in ((10, 3, 1.066), (100, 36, 1.007)):
    f, p = likelihood(n, k), k / n
    area = sum(f((i + 0.5) / 20000) for i in range(20000)) / 20000
    assert abs(math.sqrt(2 * math.pi * p * (1 - p) / n) / area - want) < 5e-4

ALT = ("(a) For 3 of 10 a skew solid curve with its top 1 at 0.3 and a symmetric dashed curve with the same top. On the left the dashed curve is higher and "
       "reaches past 0, on the right it is lower. (b) For 36 of 100 the two curves are narrow and nearly the same.")


@figure("p7-brvm-laplace", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def laplace(a, b):
    for p, n, k, x0, xt in ((a, 10, 3, -0.2, [0.3, 1]), (b, 100, 36, -0.2, [0.36, 1])):
        p.axes(x0, 1, 0, 1.03, xlabel="\\theta", ylabel="", xticks=[0] + xt, yticks=[0.5, 1], over=0.08, zero="", origin=(x0, 0))
        f, g = likelihood(n, k), curve(n, k)
        p.curve([(i / 200, f(i / 200)) for i in range(201)])
        p.curve([(x0 + (1 - x0) * i / 240, g(x0 + (1 - x0) * i / 240)) for i in range(241)], color="ink", dash="dashed", width=0.9)
        p.caption = f"{k} heads in {n} tosses"
