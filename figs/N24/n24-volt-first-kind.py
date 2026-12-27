"""N24, Chapter 1, fig:volt-first-kind. One right side f and the solutions of Ku = f for two kernels.

f(t) = t^2/2 + 0.01 sin(10t)^2 satisfies f(0) = f'(0) = 0. For the kernel 1 the solution is f'(t) = t + 0.1 sin 20t. For the
kernel t - s, which is 0 for s = t, it is f''(t) = 1 + 2 cos 20t. The program checks both equations with Simpson's rule.
"""

import math

from mhb.figlib import FULL, figure


def f(t):
    return t * t / 2 + 0.01 * math.sin(10 * t) ** 2


def f1(t):
    return t + 0.1 * math.sin(20 * t)


def f2(t):
    return 1 + 2 * math.cos(20 * t)


def simpson(g, b, n=1000):
    d = b / n
    return d / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * g(i * d) for i in range(n + 1))


for _t in (0.3, 0.8, 1.0):
    assert abs(simpson(f1, _t) - f(_t)) < 1e-9
    assert abs(simpson(lambda s: (_t - s) * f2(s), _t) - f(_t)) < 1e-9

ALT = ("Three panels for times from 0 to 1. Left: the data f, a parabola from 0 to one half with a ripple that is hard to "
       "see. Middle: the solution for the kernel 1, a straight line from 0 to 1 with a small ripple of height 0.1. Right: "
       "the solution for the kernel t minus s, a cosine wave between minus 1 and 3 with about three periods.")


@figure("n24-volt-first-kind", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def first_kind(a, b, d):
    a.axes(0, 1.08, 0, 1.15, xlabel="t", ylabel="", xticks=[1], yticks=[0.5, 1], over=0.05)
    a.function(f, 0, 1, n=300, color="series1", width=1.2)
    a.caption = r"the data $f$"
    b.axes(0, 1.08, 0, 1.15, xlabel="t", ylabel="", xticks=[1], yticks=[0.5, 1], over=0.05)
    b.function(f1, 0, 1, n=300, color="series2", width=1.2)
    b.caption = r"$u = f'$ for $k = 1$"
    d.axes(0, 1.08, -1.2, 3.3, xlabel="t", ylabel="", xticks=[1], yticks=[-1, 1, 3], over=0.12)
    d.function(f2, 0, 1, n=400, color="series3", width=1.2)
    d.caption = r"$u = f''$ for $k = t - s$"
