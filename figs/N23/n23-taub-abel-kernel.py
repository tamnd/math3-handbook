"""N23, Chapter 4, fig:taub-abel-kernel. The kernel of the Abel means and the absolute value of its transform.

Left: k(v) = e^(-v) exp(-e^(-v)), with the maximum 1/e at v = 0. Right: |Gamma(1 + 2 pi i xi)|, which is the square root
of 2 pi^2 xi / sinh(2 pi^2 xi). The program checks the maximum, the integral 1 of the kernel, and the transform by the
trapezoidal rule at three points.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def kernel(v):
    return math.exp(-v - math.exp(-v))


def transform(x):
    y = 2 * math.pi ** 2 * abs(x)
    return 1.0 if y < 1e-9 else math.sqrt(y / math.sinh(y))


def numeric(x, h=0.02):
    return abs(h * sum(kernel(h * i) * cmath.exp(-2j * math.pi * h * i * x) for i in range(-400, 2200)))


assert abs(kernel(0) - math.exp(-1)) < 1e-15 and max(kernel(i / 100) for i in range(-300, 600)) == kernel(0)
assert all(abs(numeric(x) - transform(x)) < 1e-9 for x in (0, 0.2, 0.5, 1))

ALT = ("Left: a curve with one maximum of height 1/e at v = 0. It falls to 0 quickly on the left side and more slowly on "
       "the right side. Right: a symmetric curve with the height 1 at 0. It falls to nearly 0 at -1 and 1, but it is "
       "above 0 everywhere.")


@figure("n23-taub-abel-kernel", size=(FULL * 0.95, 1.9), panels=2, aspect="auto", alt=ALT)
def abel_kernel(a, b):
    a.axes(-3, 6, 0, 0.42, xlabel="v", ylabel="k", xticks=[-2, 2, 4, 6], yticks=[math.exp(-1)],
           yticklabels=[""], over=0.35, zero="")
    a.function(kernel, -3, 6, color="series1", width=1.4)
    a.segment((0, math.exp(-1)), (1.5, math.exp(-1)), color="muted", width=0.5, dash="dotted")
    a.label((1.5, math.exp(-1)), r"\tfrac1e", pos="right", size="scriptsize", gap=3)
    b.axes(-1.05, 1.05, 0, 1.12, xlabel=r"\xi", ylabel=r"|\hat k|", xticks=[-1, -0.5, 0.5, 1], yticks=[1],
           over=0.07, zero="")
    b.function(transform, -1.05, 1.05, color="series2", width=1.4)
