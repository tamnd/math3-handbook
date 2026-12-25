"""N8, Chapter 11, fig:uncp-oscillator. The first four Hermite functions on the levels of the oscillator.

The levels are 2 pi (2n + 1). The program checks with difference quotients that -f'' + 4 pi^2 x^2 f = 2 pi (2n + 1) f
for h_n = H_n(sqrt(2 pi) x) exp(-pi x^2), n = 0, ..., 3, that the norm of h_n squared is 2^(n - 1/2) n!, and that
e_n has n zeros between the points where the level meets the parabola.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
POLY = [[1], [0, 2], [-2, 0, 4], [0, -12, 0, 8]]


def e(n, x):
    y = math.sqrt(2 * PI) * x
    h = sum(c * y ** j for j, c in enumerate(POLY[n])) * math.exp(-PI * x * x)
    return h / math.sqrt(2 ** (n - 0.5) * math.factorial(n))


LEVEL = [2 * PI * (2 * n + 1) for n in range(4)]
for n in range(4):
    for x in (-0.8, 0.15, 0.6, 1.1):
        d = 1e-4
        second = (e(n, x + d) - 2 * e(n, x) + e(n, x - d)) / (d * d)
        assert abs(-second + 4 * PI ** 2 * x * x * e(n, x) - LEVEL[n] * e(n, x)) < 1e-4
    assert abs(sum(e(n, -4 + 8 * i / 8000) ** 2 for i in range(8001)) / 1000 - 1) < 1e-9
    r = math.sqrt(LEVEL[n]) / (2 * PI)
    v = [e(n, -r + 2 * r * i / 1001) for i in range(1002)]
    assert sum(1 for a, b in zip(v, v[1:]) if a * b < 0) == n

ALT = ("The parabola 4 pi^2 x^2 and four horizontal lines at the heights 2 pi, 6 pi, 10 pi and 14 pi, at equal "
       "distances. On each line stands a normalized Hermite function e_0, e_1, e_2, e_3, with 0, 1, 2 and 3 zeros "
       "inside the parabola; outside it each function decays to its line.")
SCALE = 5.0


@figure("n8-uncp-oscillator", size=(FULL * 0.75, 2.7), aspect="auto", alt=ALT)
def oscillator(c):
    top = 54.0
    c.axes(-1.75, 1.75, 0, top, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=LEVEL,
           yticklabels=[r"2\pi", r"6\pi", r"10\pi", r"14\pi"], over=0.12, origin=(-1.75, 0))
    r = math.sqrt(top) / (2 * PI)
    c.function(lambda x: 4 * PI ** 2 * x * x, -r, r, n=200, color="ink", width=0.8, dash="dashed")
    for n in range(4):
        c.segment((-1.6, LEVEL[n]), (1.6, LEVEL[n]), color="muted", width=0.5)
        c.function(lambda x, n=n: LEVEL[n] + SCALE * e(n, x), -1.6, 1.6, n=300, color="accent", width=1.1)
        c.label((1.6, LEVEL[n]), f"e_{n}", pos="right", size="scriptsize", gap=2)
    c.label((-r, top), r"4\pi^2 x^2", pos="left", size="scriptsize", gap=4)
