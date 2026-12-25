"""N8, Chapter 12, fig:fpde-elliptic. The equation u - u'' = f for the indicator f of [-1, 1], and the transforms.

u = 1 - e^(-1) cosh x on [-1, 1] and sinh(1) e^(-|x|) outside. The program checks u(0) = 0.632 and u(1) = 0.432, that u
and u' are continuous at 1, the equation by second differences, and u(x) against the inverse transform of
sin(2 pi xi)/(pi xi (1 + 4 pi^2 xi^2)).
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def u(x):
    x = abs(x)
    return 1 - math.cosh(x) / math.e if x <= 1 else math.sinh(1) * math.exp(-x)


def fhat(x):
    return 2.0 if x == 0 else math.sin(2 * PI * x) / (PI * x)


def uhat(x):
    return fhat(x) / (1 + 4 * PI ** 2 * x * x)


assert round(u(0), 3) == 0.632 and round(u(1), 3) == 0.432
assert abs((1 - math.cosh(1) / math.e) - math.sinh(1) / math.e) < 1e-15
h = 1e-4
assert abs((u(1 + h) - u(1)) / h - (u(1) - u(1 - h)) / h) < 1e-3
for x, f in ((0.4, 1), (1.7, 0)):
    assert abs(u(x) - (u(x + h) - 2 * u(x) + u(x - h)) / h ** 2 - f) < 1e-6
    k = 0.005
    assert abs(sum(uhat(j * k) * math.cos(2 * PI * j * k * x) for j in range(-20000, 20001)) * k - u(x)) < 1e-4

ALT = ("Two panels. Left, x from -4 to 4: the box of height 1 on [-1, 1] in a thin line and a smooth hill "
       "with the value 0.632 at 0 and 0.432 at -1 and 1 and exponential tails. Right, xi from -2.5 to 2.5: the "
       "oscillating transform of the box, of height 2, in a thin line, and the transform of u, a bump of the same "
       "height at 0 that is close to 0 beyond 1/2.")


@figure("n8-fpde-elliptic", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def elliptic(left, right):
    left.axes(-4, 4, 0, 1.15, xlabel="x", ylabel="", xticks=[-3, -1, 1, 3], yticks=[0.5, 1], over=0.15, zero="",
              origin=(-4, 0))
    left.path([(-4, 0), (-1, 0), (-1, 1), (1, 1), (1, 0), (4, 0)], color="ink", width=0.6)
    left.function(u, -4, 4, n=500, color="accent", width=1.1)
    left.label((1, 0.92), "f", pos="right", size="scriptsize", gap=4)
    left.label((1.6, u(1.6)), "u", pos="above right", size="scriptsize", color="accent", gap=3)
    right.axes(-2.5, 2.5, -0.5, 2.15, xlabel=r"\xi", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1, 2], over=0.15,
               origin=(-2.5, -0.5))
    right.segment((-2.5, 0), (2.5, 0), color="muted", width=0.4)
    right.function(fhat, -2.5, 2.5, n=800, color="ink", width=0.6)
    right.function(uhat, -2.5, 2.5, n=800, color="accent", width=1.1)
    right.label((0.28, fhat(0.28)), r"\hat f", pos="right", size="scriptsize", gap=5)
    right.label((-0.18, uhat(-0.18)), r"\hat u", pos="left", size="scriptsize", color="accent", gap=9)
