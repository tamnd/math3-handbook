"""N8, Chapter 2, fig:fejr-opening. The square wave w and its partial sum S_9 w on [-pi, pi].

w = sign(theta) on (-pi, pi), and S_9 w = (4/pi)(sin t + sin 3t/3 + ... + sin 9t/9) by eq:fejr-square-sum. At the jump
the partial sum is 0, the mean of -1 and 1. Its largest value on (0, pi) is 1.18233, at theta = pi/10 = pi/(N + 1).
The program finds the maximum on a fine grid and checks the place and the value.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
N = 9


def S(x, n=N):
    return 4 / PI * sum(math.sin(k * x) / k for k in range(1, n + 1, 2))


grid = [i * PI / 200000 for i in range(1, 200000)]
top = max(S(x) for x in grid)
assert sorted({round(x, 4) for x in grid if S(x) > top - 1e-9}) == [round(PI / 10, 4), round(PI - PI / 10, 4)]
assert round(S(PI / 10), 5) == 1.18233 and abs(top - S(PI / 10)) < 1e-9   # the peaks at pi/10 and 9 pi/10
assert abs(S(0)) < 1e-15 and abs(S(PI)) < 1e-12 and abs(S(-PI / 10) + S(PI / 10)) < 1e-12

ALT = ("On the interval from -pi to pi, the square wave is a step at height -1 on the left half and 1 on the right "
       "half. Its partial sum S_9 is a wavy curve that passes through 0 at the jump, rises past 1 to the marked "
       "peak 1.18233 at pi/10, and then oscillates around 1 with smaller waves.")


@figure("n8-fejr-opening", size=(FULL * 0.95, 2.0), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-PI - 0.1, PI + 0.3, -1.45, 1.5, xlabel=r"\theta", ylabel="", xticks=[-PI, PI / 10, PI],
           xticklabels=[r"-\pi", r"\frac{\pi}{10}", r"\pi"], yticks=[-1, 1], over=0.2, zero="")
    c.segment((-PI, -1), (0, -1), color="ink", width=1.0)
    c.segment((0, 1), (PI, 1), color="ink", width=1.0)
    c.function(S, -PI, PI, n=900, color="accent")
    c.point((PI / 10, S(PI / 10)), label="1.18233", pos="above right", color="accent", size="scriptsize")
    c.point((0, 0), color="accent")
    c.label((-2.2, -1), "w", pos="below", size="footnotesize", gap=3)
    c.label((-1.9, S(-1.9)), "S_9 w", pos="above", size="footnotesize", color="accent", gap=5)
