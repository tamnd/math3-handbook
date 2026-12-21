"""N8, Chapter 6, fig:plch-autocorrelation. A function, its autocorrelation and its energy spectrum.

f(x) = e^{-x} for x >= 0 and 0 for x < 0. Its autocorrelation is A_f(x) = (1/2) e^{-|x|}, and
|f^(xi)|^2 = 1/(1 + 4 pi^2 xi^2). The program checks A_f by quadrature at a few points, A_f(0) = ||f||_2^2 = 1/2,
and that the area under |f^|^2 over [-2000, 2000] plus the tail 1/(2 pi^2 2000) is 1/2.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def simpson(f, a, b, m):
    h = (b - a) / m
    return (f(a) + f(b) + sum((4 if j % 2 else 2) * f(a + j * h) for j in range(1, m))) * h / 3


def f(x):
    return math.exp(-x) if x >= 0 else 0.0


def A(x):
    return 0.5 * math.exp(-abs(x))


def spec(xi):
    return 1 / (1 + 4 * PI * PI * xi * xi)


for x in (0.0, 0.7, -1.5):
    lo = max(0.0, -x)
    assert abs(simpson(lambda y: f(y) * f(y + x), lo, lo + 40, 40000) - A(x)) < 1e-9
assert A(0) == 0.5 and abs(simpson(lambda y: f(y) ** 2, 0, 40, 40000) - 0.5) < 1e-9
assert abs(2 * simpson(spec, 0, 2000, 400000) + 1 / (2 * PI * PI * 2000) - 0.5) < 1e-7

ALT = ("Three panels. Left: f, zero for negative x, jumping to 1 at 0 and decaying like e^-x. Middle: the "
       "autocorrelation, an even tent-shaped curve (1/2) e^-|x| with a corner at 0, where it equals 1/2. Right: "
       "|f^(xi)|^2 = 1/(1 + 4 pi^2 xi^2), an even bell-shaped curve of height 1 and total area 1/2.")


@figure("n8-plch-autocorrelation", size=(FULL * 0.95, 1.7), panels=3, share=False, aspect="auto", alt=ALT)
def auto(a, b, c):
    a.axes(-2, 3, 0, 1.2, xlabel="x", ylabel="", xticks=[-1, 1, 2], yticks=[1], over=0.2)
    a.segment((-2, 0), (0, 0), color="accent", width=1.0)
    a.function(f, 1e-9, 3, n=200, color="accent", width=1.0)
    a.point((0, 1), color="accent", r=1.4)
    a.point((0, 0), color="accent", r=1.4, hollow=True)
    a.label((1.0, f(1.0)), "f", pos="above right", size="scriptsize", gap=3)
    b.axes(-3, 3, 0, 0.62, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[0.5],
           yticklabels=[r"\frac12"], over=0.2)
    b.function(A, -3, 3, n=300, color="accent", width=1.0)
    b.label((1.0, A(1.0)), "A_f", pos="above right", size="scriptsize", gap=3)
    c.axes(-1, 1, 0, 1.2, xlabel=r"\xi", ylabel="", xticks=[-0.5, 0.5], yticks=[1], over=0.08)
    pts = [(-1 + 2 * i / 300, spec(-1 + 2 * i / 300)) for i in range(301)]
    c.region([(-1, 0)] + pts + [(1, 0)], color="accent")
    c.function(spec, -1, 1, n=300, color="accent", width=1.0)
    c.label((0.25, spec(0.25)), r"|\hat f|^2", pos="above right", size="scriptsize", gap=3)
