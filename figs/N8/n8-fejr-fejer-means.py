"""N8, Chapter 2, fig:fejr-fejer-means. The Fejer means of the square wave, against its partial sums.

sigma_N w(theta) = (4/pi) sum_{k odd <= N} (1 - k/(N + 1)) sin(k theta)/k, by eq:fejr-fejer-mean and
eq:fejr-square-sum. The program checks this against the mean of S_0 w, ..., S_N w, that sigma_9 w and sigma_99 w
stay strictly between -1 and 1 on a fine grid, and that the peak of S_99 w on (0, pi) is 1.17901, at pi/100.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def S(n, x):
    return 4 / PI * sum(math.sin(k * x) / k for k in range(1, n + 1, 2))


def sigma(n, x):
    return 4 / PI * sum((1 - k / (n + 1)) * math.sin(k * x) / k for k in range(1, n + 1, 2))


for x in (0.1, 1.3, -2.2):
    assert abs(sigma(9, x) - sum(S(k, x) for k in range(10)) / 10) < 1e-12
GRID = [-PI + i * 2 * PI / 6000 for i in range(6001)]
for n in (9, 99):
    assert all(-1 < sigma(n, x) < 1 for x in GRID)
xs = [i * 0.4 / 20000 for i in range(1, 20000)]
xm = max(xs, key=lambda x: S(99, x))
assert abs(xm - PI / 100) < 1e-4 and round(S(99, PI / 100), 5) == 1.17901

ALT = ("Two panels. Left: on the interval from -pi to pi, the Fejer means sigma_9 and sigma_99 of the square wave, "
       "smooth curves that cross 0 at the jump and approach -1 and 1 without crossing them. Right: near the jump, "
       "on the interval from 0 to 0.4, the partial sum S_99 rises past 1 to the peak 1.17901, while sigma_99 rises "
       "to 1 without passing it.")


@figure("n8-fejr-fejer-means", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def means(left, right):
    left.axes(-PI - 0.1, PI + 0.3, -1.4, 1.5, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
              xticklabels=[r"-\pi", r"\pi"], yticks=[-1, 1], over=0.2, zero="")
    left.function(lambda x: sigma(9, x), -PI, PI, n=600, color="series1", width=0.9, dash="dashed")
    left.function(lambda x: sigma(99, x), -PI, PI, n=1200, color="series2", width=0.9)
    left.label((1.5, sigma(9, 1.5)), r"\sigma_9 w", pos="below", size="scriptsize", color="series1", gap=4)
    left.label((-1.5, sigma(99, -1.5)), r"\sigma_{99} w", pos="above", size="scriptsize", color="series2", gap=4)
    left.caption = r"$\sigma_9 w$ and $\sigma_{99} w$"
    right.axes(0, 0.4, -0.1, 1.35, xlabel=r"\theta", ylabel="", xticks=[PI / 100, 0.2, 0.3],
               xticklabels=[r"\frac{\pi}{100}", "0.2", "0.3"], yticks=[1], over=0.02)
    right.segment((0, 1), (0.4, 1), color="muted", width=0.5, dash="dashed")
    right.function(lambda x: S(99, x), 0, 0.4, n=500, color="series1", width=0.9)
    right.function(lambda x: sigma(99, x), 0, 0.4, n=300, color="series2", width=0.9)
    right.point((PI / 100, S(99, PI / 100)), label="1.17901", pos="right", color="series1", size="scriptsize")
    right.label((0.3, S(99, 0.3)), "S_{99} w", pos="above", size="scriptsize", color="series1", gap=5)
    right.label((0.12, sigma(99, 0.12)), r"\sigma_{99} w", pos="below right", size="scriptsize", color="series2", gap=3)
    right.caption = "near the jump"
