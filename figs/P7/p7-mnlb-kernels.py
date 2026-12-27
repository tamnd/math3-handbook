"""P7, Chapter 8, fig:mnlb-kernels. The kernel 3(1 - u^2)/4 of the order 2 and the kernel 15(1 - u^2)(3 - 7u^2)/32 of the order 4,
and the means of the two estimates of the normal density for h = 1.5. The program checks the moments and the values at 0.
"""

import math

from mhb.figlib import FULL, figure


def two(u):
    return 0.75 * (1 - u * u)


def four(u):
    return 15 / 32 * (1 - u * u) * (3 - 7 * u * u)


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def simpson(f, n=200):
    h = 2 / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(-1 + i * h) for i in range(n + 1))


def mean(k, x):
    """The mean of the estimate at x for h = 1.5."""
    return simpson(lambda u: k(u) * phi(x + 1.5 * u))


assert abs(simpson(two) - 1) < 1e-9 and abs(simpson(four) - 1) < 1e-6
assert abs(simpson(lambda u: u * u * two(u)) - 0.2) < 1e-6 and abs(simpson(lambda u: u * u * four(u))) < 1e-6
XS = [-3 + 0.06 * i for i in range(101)]
FAR_TWO = max(abs(mean(two, x) - phi(x)) for x in XS)
FAR_FOUR = max(abs(mean(four, x) - phi(x)) for x in XS)
assert abs(mean(two, 0) - 0.33) < 5e-3 and abs(mean(four, 0) - 0.39) < 5e-3 and FAR_FOUR < 0.15 * FAR_TWO

US = [-1 + 0.02 * i for i in range(101)]
ALT = ("(a) Two hills on the interval from -1 to 1. The dashed one has the height 0.75 and is positive. The solid one is higher, "
       "with the height 1.41, and lies a little below 0 near both ends. (b) Three hills over the interval from -3 to 3. The dotted "
       "one has the height 0.40. The solid one is close to it, with the height 0.39. The dashed one is lower at the top, with 0.33, and "
       "higher at the sides.")


@figure("p7-mnlb-kernels", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def kernels(a, b):
    a.axes(-1.3, 1.3, -0.35, 1.5, xlabel="u", ylabel="", xticks=[-1, 1], xticklabels=["", ""], yticks=[0.5, 1], over=0.1, zero="")
    a.label((-1, 0), "-1", pos="above left", size="footnotesize")
    a.label((1, 0), "1", pos="above right", size="footnotesize")
    a.curve([(u, two(u)) for u in US], color="ink", width=0.9, dash="dashed")
    a.curve([(u, four(u)) for u in US])
    b.axes(-3, 3, 0, 0.42, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[0.2, 0.4], over=0.03, zero="", origin=(-3, 0))
    b.curve([(x, mean(two, x)) for x in XS], color="ink", width=0.9, dash="dashed")
    b.curve([(x, mean(four, x)) for x in XS])
    b.curve([(x, phi(x)) for x in XS], color="ink", width=1.3, dash="dotted")
