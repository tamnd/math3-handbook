"""S22, Chapter 4, fig:nor-opening (index.md).

The chances of 30 to 70 heads in 100 tosses of a fair coin, drawn as bars of width 1, with the normal curve of mean 50
and standard deviation 5 over them. The bars from 45 to 55 are darker; their total area is 0.7287.
"""
from mhb.figlib import FULL, figure

from s22_nor_draw import binom, density_bars, normal, scaled, yaxis

SY = 50

N, P = 100, 0.5
KS = range(30, 71)
H = [binom(N, P, k) for k in KS]
EDGES = [k - 0.5 for k in KS] + [70.5]
REST = 1 - sum(H)
assert REST < 1e-4
MID = sum(binom(N, P, k) for k in range(45, 56))
assert abs(MID - 0.7287) < 5e-5
f = normal(50, 5)
assert abs(f(50) - 0.0798) < 5e-5 and abs(binom(N, P, 50) - 0.0796) < 5e-5


@figure("s22-nor-opening", size=(FULL, 2.2), aspect="auto", alt="Narrow bars for the numbers of heads from 30 to 70 in 100 tosses of a fair coin. They rise to a peak of about 0.08 at 50 heads and fall off on both sides in the shape of a bell. The bars from 45 to 55 are darker. A smooth bell-shaped curve with its top at 50 runs through the tops of the bars.")
def opening(c):
    yt, yl = yaxis([0.02, 0.04, 0.06, 0.08], SY)
    c.axes(29, 71.5, 0, SY * 0.09, xlabel="k", ylabel="", xticks=[30, 35, 40, 45, 50, 55, 60, 65, 70],
           yticks=yt, yticklabels=yl, origin=(29, 0), zero="")
    # The bars carry almost all the area; the rest (below 30 and above 70) is under 0.0001.
    H2 = list(H)
    H2[20] += REST
    density_bars(c, EDGES, H2, shade=set(range(15, 26)), sy=SY)
    c.function(scaled(f, SY), 29, 71, color="accent")
