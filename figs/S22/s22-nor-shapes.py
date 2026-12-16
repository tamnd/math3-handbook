"""S22, Chapter 4, fig:nor-shapes (05-nor-data.md).

Two invented lists of 20 values on a density scale, each with the normal curve of its own mean and SD.
(a) Heights in cm: mean 170.5, SD 7.41; the normal curve follows the bars. (b) Waiting times in minutes: mean 10,
SD 8.15; the bars are skewed to the right and the normal curve spills below 0.
"""
import math

from mhb.figlib import FULL, figure

from s22_nor_draw import Phi, density_bars, normal, scaled

SY = 45

HEIGHTS = [156, 160, 162, 164, 165, 166, 167, 168, 169, 170, 170, 171, 172, 173, 174, 176, 178, 180, 184, 185]
WAITS = [2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 7, 8, 9, 10, 12, 14, 17, 21, 26, 33]


def mean_sd(xs):
    m = sum(xs) / len(xs)
    return m, math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs))


def bars(xs, edges):
    n = len(xs)
    counts = [sum(1 for x in xs if edges[i] <= x < edges[i + 1]) for i in range(len(edges) - 1)]
    assert sum(counts) == n
    return [cnt / (n * (edges[i + 1] - edges[i])) for i, cnt in enumerate(counts)]


MH, SH = mean_sd(HEIGHTS)
MW, SW = mean_sd(WAITS)
assert abs(MH - 170.5) < 1e-9 and abs(SH - 7.41) < 5e-3
assert abs(MW - 10) < 1e-9 and abs(SW - 8.15) < 5e-3
assert abs(Phi((0 - MW) / SW) - 0.11) < 5e-3
EH = list(range(155, 191, 5))
EW = list(range(0, 36, 5))


@figure("s22-nor-shapes", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt="Two histograms on a density scale, each with a normal curve. (a) Heights from 155 to 190 cm: the bars rise to a peak near 170 and fall again, and the curve follows them. (b) Waiting times from 0 to 35 minutes: the tallest bar is from 5 to 10 minutes and a long tail runs to the right; the curve is too low at the peak and runs below 0 on the left.")
def shapes(a, b):
    a.axes(150, 192, 0, SY * 0.085, xlabel="", ylabel="", xticks=[155, 165, 175, 185], yticks=(), origin=(150, 0),
           zero="")
    density_bars(a, EH, bars(HEIGHTS, EH), sy=SY)
    a.function(scaled(normal(MH, SH), SY), 150, 192, color="accent")
    a.caption = "heights, cm"
    b.axes(-10, 36, 0, SY * 0.085, xlabel="", ylabel="", xticks=[-10, 0, 10, 20, 30], yticks=(), origin=(-10, 0),
           zero="")
    density_bars(b, EW, bars(WAITS, EW), sy=SY)
    b.function(scaled(normal(MW, SW), SY), -10, 36, color="accent")
    b.caption = "waiting times, minutes"
