"""N1, Chapter 14, fig:fs-blancmange. Takagi's function T(x), the sum of s(2^k x)/2^k over k >= 0, where s(x) is the
distance from x to the nearest integer.

(a) The partial sums T_1, T_2 and T_3 (the sums of the first 1, 2 and 3 terms) and T, drawn from 30 terms; the error of
that is at most 2^-30. T(1/2) = T(1/4) = 1/2 and T(1/3) = 2/3, the largest value. (b) T on [1/4, 1/2]. For x = 1/4 + t/4
the first two terms add up to 1/2, and the remaining terms give T(t)/4, so T(1/4 + t/4) = 1/2 + T(t)/4: the window
holds a copy of the whole graph, a quarter as high, on the dashed line y = 1/2. The program checks these values and
the identity on a grid.
"""

from mhb.figlib import FULL, figure, style


def sd(x):
    return abs(x - round(x))


def T(x, n=30):
    return sum(sd(2 ** k * x) / 2 ** k for k in range(n))


GRID = [i / 3 / 1024 for i in range(3 * 1024 + 1)]
assert abs(T(0.5) - 0.5) < 1e-12 and abs(T(0.25) - 0.5) < 1e-12 and abs(T(1 / 3) - 2 / 3) < 1e-8
assert max(T(x) for x in GRID) <= 2 / 3 + 1e-8
assert all(abs(T(0.25 + t / 4) - (0.5 + T(t) / 4)) < 1e-8 for t in GRID)


@figure("n1-blancmange", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt="Left: a tent, then curves with more and more corners above it, and the final jagged curve shaped like a blancmange with its highest points near one third and two thirds. Right: the part of the jagged curve between one quarter and one half, which looks like the whole curve set on a dashed horizontal line at height one half.")
def blanc(a, b):
    a.axes(0, 1.1, 0, 0.78, xlabel="x", ylabel="", xticks=[0.25, 1 / 3, 0.5, 1], yticks=[0.5, 2 / 3],
           xticklabels=[r"\tfrac14", r"\tfrac13", r"\tfrac12", "1"], yticklabels=[r"\tfrac12", r"\tfrac23"])
    for i, n in enumerate((1, 2, 3)):
        a.function(lambda x, n=n: T(x, n), 0, 1, n=2 ** (n + 1) * 8, color="accent", dash=style.SERIES_DASH[i + 1])
    a.function(T, 0, 1, n=2048, color="accent")
    a.caption = r"$T_1$, $T_2$, $T_3$ and $T$"
    b.axes(0.25, 0.53, 0.4, 0.7, xlabel="x", ylabel="", xticks=[0.25, 1 / 3, 0.5], yticks=[0.5, 2 / 3],
           xticklabels=[r"\tfrac14", r"\tfrac13", r"\tfrac12"], yticklabels=[r"\tfrac12", r"\tfrac23"], origin=(0.25, 0.4), zero="", over=0.03)
    b.segment((0.25, 0.5), (0.5, 0.5), color="muted", width=style.CTRL, dash="dashed")
    b.function(T, 0.25, 0.5, n=2048, color="accent")
    b.caption = r"$T$ on $[\tfrac14, \tfrac12]$"
