"""P7, Chapter 11, fig:brvm-uniform. The posterior density of t = n (theta - M) for the uniform law on (0, theta) with the maximum
M = 0.9: for the prior density 1/theta, for the gamma prior with the shape 20 and the rate 10, and the exponential density with
the mean 0.9.
"""

import math

from mhb.figlib import FULL, figure

M, END = 0.9, 5.0


def first(n):
    return lambda t: (1 + t / (n * M)) ** (-n - 1) / M


def limit(t):
    return math.exp(-t / M) / M


def second(n):
    """The density for the gamma prior; the constant comes from a sum over theta in (M, M + 12)."""
    f = lambda x: math.exp((19 - n) * math.log(x / M) - 10 * (x - M))  # noqa: E731
    total = sum(f(M + 12 * (i + 0.5) / 60000) for i in range(60000)) * 12 / 60000
    return lambda t: f(M + t / n) / (n * total)


assert abs(20 / 10 - 2) < 1e-12 and abs(20 / 10 ** 2 - 0.2) < 1e-12
for n in (10, 100):
    f = first(n)
    assert abs(sum(f(0.005 * (i + 0.5)) for i in range(200000)) * 0.005 - 1) < 1e-3
assert abs((M / 1.0) ** 10 - 0.3487) < 5e-5


def gap(n):
    return max(abs(second(n)(0.05 * i) - limit(0.05 * i)) for i in range(100))


assert gap(100) < gap(10)
GAPS = (second(10)(0), second(100)(0))
print("gamma prior at t = 0:", GAPS)

ALT = ("Two panels with three falling curves on the range from 0 to 5. The solid and the dashed curve start at 1.11 and nearly agree. The dotted curve of "
       "the gamma prior starts lower. (a) For n = 10 it is nearly flat at first and much higher on the right. (b) For n = 100 it is near the others.")


@figure("p7-brvm-uniform", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def uniform(a, b):
    for p, n in ((a, 10), (b, 100)):
        p.axes(0, END, 0, 1.15, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 1], over=0.25, zero="0")
        ts = [END * i / 120 for i in range(121)]
        f, g = first(n), second(n)
        p.curve([(t, f(t)) for t in ts])
        p.curve([(t, limit(t)) for t in ts], color="ink", dash="dashed", width=0.9)
        p.curve([(t, g(t)) for t in ts], color="ink", dash="dotted", width=1.1)
        p.caption = f"$n = {n}$"
