"""N8, Chapter 6, fig:plch-truncation. The transforms of the truncations of sin(pi x)/(pi x).

s_R^(xi) = (Si(pi R (1 + 2 xi)) + Si(pi R (1 - 2 xi))) / pi, by eq:plch-truncated, drawn for R = 2 and R = 8
with the box chi dashed. Si is computed by Simpson's rule. The program checks the formula against the integral
of sin(pi x)/(pi x) cos(2 pi x xi) over [-R, R] at a few points, that s_R^(0) = (2/pi) Si(pi R), and that the
peak of s_8^ on [0, 1] on the grid of step 1/20000 is 1.0962, at xi = 0.4375.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def simpson(f, a, b, m):
    h = (b - a) / m
    return (f(a) + f(b) + sum((4 if j % 2 else 2) * f(a + j * h) for j in range(1, m))) * h / 3


def sinc_t(t):
    return 1.0 if t == 0 else math.sin(t) / t


def Si(x):
    if x < 0:
        return -Si(-x)
    return simpson(sinc_t, 0, x, 2 * (int(x * 20) + 10))


def sR(r, xi):
    return (Si(PI * r * (1 + 2 * xi)) + Si(PI * r * (1 - 2 * xi))) / PI


def direct(r, xi):
    f = lambda x: (1.0 if x == 0 else math.sin(PI * x) / (PI * x)) * math.cos(2 * PI * x * xi)
    return 2 * simpson(f, 0, r, 4000)


for r in (2, 8):
    for xi in (0.0, 0.3, 0.55, 1.1):
        assert abs(sR(r, xi) - direct(r, xi)) < 1e-6
    assert abs(sR(r, 0) - 2 / PI * Si(PI * r)) < 1e-12
# The peak for R = 8 near the jump: a coarse scan, then the fine grid near it.
coarse = max((i / 400 for i in range(401)), key=lambda x: sR(8, x))
fine = [round(coarse * 20000) + k for k in range(-60, 61)]
J = max(fine, key=lambda j: sR(8, j / 20000))
assert J / 20000 == 0.4375 and round(sR(8, J / 20000), 4) == 1.0962

ALT = ("The transforms of the truncations of sin(pi x)/(pi x) to [-R, R], for R = 2 and R = 8, on the interval "
       "from -1.2 to 1.2, with the box dashed. Both curves are close to 1 in the middle and to 0 outside, ripple "
       "around these values, and overshoot near the jumps at -1/2 and 1/2; for R = 8 the peak is 1.0962 at 0.4375.")


@figure("n8-plch-truncation", size=(FULL * 0.95, 2.1), aspect="auto", alt=ALT)
def truncation(c):
    c.axes(-1.2, 1.2, -0.2, 1.3, xlabel=r"\xi", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1],
           xticklabels=["-1", r"-\frac12", "0", r"\frac12", "1"], yticks=[1], over=0.08, origin=(-1.2, 0))
    c.path([(-1.2, 0), (-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0), (1.2, 0)], color="muted", width=0.6, dash="dashed")
    c.function(lambda x: sR(2, x), -1.2, 1.2, n=300, color="series1", width=0.9, dash="dotted")
    c.function(lambda x: sR(8, x), -1.2, 1.2, n=600, color="series2", width=0.9)
    c.label((-0.3, sR(2, -0.3)), r"R = 2", pos="above", size="scriptsize", color="series1", gap=4)
    c.label((0.2, sR(8, 0.2)), r"R = 8", pos="below", size="scriptsize", color="series2", gap=6)
    c.point((0.4375, sR(8, 0.4375)), label="1.0962", pos="above right", color="series2", size="scriptsize")
