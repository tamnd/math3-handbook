"""N8, Chapter 1, fig:fser-triangle. The triangle wave, its partial sums S_1, S_5, S_10, and their errors.

The triangle wave is |theta| on [-pi, pi], with coefficients pi/2 at n = 0 and -2/(pi n^2) at odd n, so
S_N(theta) = pi/2 - (4/pi) sum_{k odd <= N} cos(k theta)/k^2; S_10 = S_9, since the even coefficients vanish. The error
|theta| - S_N(theta) = -(4/pi) sum_{k odd > N} cos(k theta)/k^2 is largest in size at 0 and at pi, where it is
-(4/pi) t_N and (4/pi) t_N, with t_N = sum_{k odd > N} 1/k^2 = pi^2/8 - sum_{k odd <= N} 1/k^2. The sup errors are 0.2976,
0.1052 and 0.0635 for N = 1, 5, 10. The program checks them on a grid of 4001 points.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
NS = ((1, "series1", "dashed", 0.2976), (5, "series2", "dotted", 0.1052), (10, "series3", "solid", 0.0635))


def S(N):
    return lambda t: PI / 2 - 4 / PI * sum(math.cos(k * t) / k ** 2 for k in range(1, N + 1, 2))


def err(N):
    return lambda t: abs(t) - S(N)(t)


GRID = [-PI + 2 * PI * i / 4000 for i in range(4001)]
for N, _, _, want in NS:
    tail = 4 / PI * (PI * PI / 8 - sum(1 / k ** 2 for k in range(1, N + 1, 2)))
    sup = max(abs(err(N)(t)) for t in GRID)
    assert abs(sup - tail) < 1e-12 and round(sup, 4) == want
    assert abs(err(N)(0) + tail) < 1e-12 and abs(err(N)(PI) - tail) < 1e-12
assert all(abs(S(10)(t) - S(9)(t)) < 1e-15 for t in GRID[::100])

ALT = ("Two panels on the interval from -pi to pi. Left: the triangle wave y = |theta| with the partial sums S_1, S_5 "
       "and S_10 of its Fourier series; S_1 is a single cosine wave, and S_5 and S_10 are hard to tell from the "
       "triangle except at the corners. Right: the errors |theta| - S_N, which oscillate and are largest in size at 0 "
       "and at plus or minus pi, with sup errors 0.2976, 0.1052 and 0.0635.")


@figure("n8-fser-triangle", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def triangle(left, right):
    left.axes(-PI - 0.1, PI + 0.4, 0, 3.5, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
              xticklabels=[r"-\pi", r"\pi"], yticks=[PI], yticklabels=[r"\pi"], over=0.3, zero="0")
    left.polyline([(-PI, PI), (0, 0), (PI, PI)], color="ink", width=1.2)
    for N, col, dash, _ in NS:
        left.function(S(N), -PI, PI, n=500, color=col, width=0.8, dash=dash)
    left.label((0.6, S(1)(0.6)), "S_1", pos="below right", size="scriptsize", color="series1", gap=3)
    left.caption = r"$|\theta|$ and $S_1$, $S_5$, $S_{10}$"
    right.axes(-PI - 0.1, PI + 0.4, -0.33, 0.33, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
               xticklabels=[r"-\pi", r"\pi"], yticks=[-0.2976, 0.1052], yticklabels=["-0.2976", "0.1052"], over=0.3,
               zero="", halo=True)
    for N, col, dash, _ in NS:
        right.function(err(N), -PI, PI, n=800, color=col, width=0.8, dash=dash)
    right.label((0, err(1)(0)), "N = 1", pos="right", size="scriptsize", color="series1", gap=4)
    right.caption = r"the errors $|\theta| - S_N$"
