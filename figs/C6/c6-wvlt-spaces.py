"""C6, Chapter 7, fig:wvlt-spaces. Projections of one function on the Haar spaces V_2, V_3, V_4 and V_5.

The function is f(x) = 1/2 + (2/5) sin(2 pi x) on [0, 1], plus 3/5 for x >= 7/10. The value of the projection P_j f
on an interval of length 2^-j is the mean value of f there, computed from the antiderivative. The program checks that
the largest error is at least 0.3 on the interval with the jump at every scale, and that the largest error on all
other intervals is at most 1.6 * 2^-j.
"""

import math

from mhb.figlib import FULL, figure

JUMP = 0.7


def f(x):
    return 0.5 + 0.4 * math.sin(2 * math.pi * x) + (0.6 if x >= JUMP else 0)


def total(x):
    return 0.5 * x - 0.2 / math.pi * math.cos(2 * math.pi * x) + 0.6 * max(x - JUMP, 0)


def projection(j):
    n = 2 ** j
    return [n * (total((k + 1) / n) - total(k / n)) for k in range(n)]


for scale in range(2, 6):
    size = 2 ** scale
    for i, u in enumerate(projection(scale)):
        worst = max(abs(f((i + t / 200) / size) - u) for t in range(200))
        assert worst >= 0.3 if i <= size * JUMP < i + 1 else worst <= 1.6 / size, (scale, i, worst)

ALT = ("Four panels with the same thin curve on [0, 1]: a wave that jumps up at x = 0.7. The thick step functions "
       "have 4, 8, 16 and 32 steps. They come closer to the curve from panel to panel, but one step at the jump "
       "misses it each time.")


@figure("c6-wvlt-spaces", size=(FULL * 0.95, 2.9), panels=4, cols=2, share=False, aspect="auto", alt=ALT)
def spaces(*panels):
    for j, c in enumerate(panels, 2):
        c.axes(0, 1, 0, 1.2, xlabel="x", ylabel="", xticks=[1], yticks=[1], over=0.07)
        c.function(f, 0, JUMP - 1e-9, color="ink", width=0.5)
        c.function(f, JUMP, 1, color="ink", width=0.5)
        v = projection(j)
        n = 2 ** j
        c.path([p for k, u in enumerate(v) for p in ((k / n, u), ((k + 1) / n, u))], color="accent", width=1.1)
        c.label((0.45, 1.05), f"P_{j} f", pos="center", size="footnotesize")
