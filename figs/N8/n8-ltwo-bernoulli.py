"""N8, Chapter 3, fig:ltwo-bernoulli. The periodic Bernoulli functions g_k(theta) = B_k({theta/2pi}), k = 1, ..., 4.

B_1(x) = x - 1/2, B_2(x) = x^2 - x + 1/6, B_3(x) = x^3 - 3x^2/2 + x/2, B_4(x) = x^4 - 2x^3 + x^2 - 1/30. The function
g_1 jumps by 1 at the multiples of 2pi; g_2, g_3, g_4 are continuous, since B_k(0) = B_k(1) for k >= 2. Also
g_2(0) = 1/6 = zeta(2)/pi^2 and g_4(0) = -1/30 = -3 zeta(4)/pi^4. The program checks the Fourier series
g_k(theta) = -k! sum_{n != 0} e^(i n theta)/(2 pi i n)^k at a few points, the jump, the continuity, and the two
values, with zeta(2) and zeta(4) summed directly.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
B = {1: lambda x: x - 0.5, 2: lambda x: x * x - x + 1 / 6, 3: lambda x: x ** 3 - 1.5 * x * x + 0.5 * x,
     4: lambda x: x ** 4 - 2 * x ** 3 + x * x - 1 / 30}


def g(k, t):
    return B[k]((t / (2 * PI)) % 1.0)


def series(k, t, N=20000):
    s = sum((math.cos(n * t - k * PI / 2)) / (2 * PI * n) ** k for n in range(1, N + 1))
    return -math.factorial(k) * 2 * s


for k in (2, 3, 4):
    for t in (0.0, 1.0, 2.5, 4.0):
        assert abs(series(k, t) - g(k, t)) < 1e-5
    assert abs(B[k](0) - B[k](1)) < 1e-12
for t in (1.0, 2.5, 4.0):
    assert abs(series(1, t, 200000) - g(1, t)) < 1e-4
assert abs(B[1](1) - B[1](0) - 1) < 1e-12
z2 = sum(1 / n ** 2 for n in range(1, 10 ** 6)) + 1e-6
z4 = sum(1 / n ** 4 for n in range(1, 10 ** 4))
assert abs(g(2, 0) - z2 / PI ** 2) < 1e-9 and abs(g(4, 0) + 3 * z4 / PI ** 4) < 1e-9

ALT = ("The graphs of four periodic functions on the interval from -2 pi to 2 pi. g_1 is a sawtooth that climbs from "
       "-1/2 to 1/2 on each period and drops back at -2 pi, 0 and 2 pi. g_2 is a chain of parabolic arcs with value "
       "1/6 at the multiples of 2 pi and -1/12 halfway between. g_3 and g_4 are small waves: g_3 is 0 at the "
       "multiples of pi, and g_4 has the value -1/30 at the multiples of 2 pi.")


@figure("n8-ltwo-bernoulli", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def bernoulli(c):
    c.axes(-2 * PI - 0.1, 2 * PI + 0.7, -0.58, 0.62, xlabel=r"\theta", ylabel="", xticks=[-2 * PI, -PI, PI, 2 * PI],
           xticklabels=[r"-2\pi", r"-\pi", r"\pi", r"2\pi"], yticks=[-0.5, 1 / 6, 0.5],
           yticklabels=[r"-\tfrac12", r"\tfrac16", r"\tfrac12"], over=0.1, zero="", halo=True)
    for j in (-1, 0):
        a, b = j * 2 * PI, (j + 1) * 2 * PI
        c.segment((a, B[1](0)), (b, B[1](1)), color="series1", width=0.9)
    for k, col, dash in ((2, "series2", "dashed"), (3, "series3", "dotted"), (4, "series4", "dash dot")):
        c.function(lambda t, k=k: g(k, t), -2 * PI, 2 * PI, n=800, color=col, width=0.9, dash=dash)
    c.label((-2 * PI + 5.6, B[1](5.6 / (2 * PI))), "g_1", pos="above left", size="scriptsize", color="series1",
            gap=2)
    c.label((PI, -1 / 12), "g_2", pos="below", size="scriptsize", color="series2", gap=2)
    c.label((-1.5 * PI, g(3, -1.5 * PI)), "g_3", pos="above", size="scriptsize", color="series3", gap=2)
    c.label((0, -1 / 30), "g_4", pos="below right", size="scriptsize", color="series4", gap=2)
