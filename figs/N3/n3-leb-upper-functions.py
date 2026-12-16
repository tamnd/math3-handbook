"""N3, Chapter 13, fig:leb-upper-functions.

The function f(x) = x^(-1/2) on (0, 1], and the step functions s_2 and s_3 below it. The step function s_n takes on
the open piece ((i-1)/2^n, i/2^n) the value f(i/2^n), the infimum of f on the piece, and the value f at the dyadic
points. The integrals are 1.3922 for s_2 and 1.5455 for s_3; they increase to the integral 2 of f. The picture cuts the
y-axis at 6, so the graph starts at x = 1/36.

The method: the program forms the step values and checks the two integrals.
"""

from mhb.figlib import FULL, figure


def f(x):
    return x ** -0.5


def steps(n):
    m = 2 ** n
    return [((i - 1) / m, i / m, f(i / m)) for i in range(1, m + 1)]


S2, S3 = steps(2), steps(3)
I2 = sum((hi - lo) * v for lo, hi, v in S2)
I3 = sum((hi - lo) * v for lo, hi, v in S3)
assert round(I2, 4) == 1.3922 and round(I3, 4) == 1.5455 and I2 < I3 < 2
ALT = ("The graph of 1 over the square root of x on (0, 1], which rises without bound near 0. Under it, a shaded "
       "staircase with four steps, and an outlined staircase with eight steps that lies between the shaded one "
       "and the graph.")


@figure("n3-leb-upper-functions", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def upper(a):
    a.axes(0, 1.08, 0, 6.3, xlabel="x", ylabel="", xticks=[0.25, 0.5, 1], yticks=[1, 2, 3],
           xticklabels=[r"\tfrac14", r"\tfrac12", "1"])
    for lo, hi, v in S2:
        a.region([(lo, 0), (hi, 0), (hi, v), (lo, v)], color="series1", edge="series1", width=0.4)
    pts = []
    for lo, hi, v in S3:
        pts += [(lo, v), (hi, v)]
    pts = [(0, 0)] + pts + [(1, 0)]
    a.polyline(pts, color="series2", width=1.0)
    a.function(f, 1 / 36, 1, n=200, color="ink", width=1.1)
    a.label((0.25, 2), "s_2", pos="above right", size="footnotesize", color="series1")
    a.label((0.125, f(0.125)), "s_3", pos="above right", size="footnotesize", color="series2")
