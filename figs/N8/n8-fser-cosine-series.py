"""N8, Chapter 1, fig:fser-cosine-series. The sum of cos(kx)/k^2 and its closed form.

On [0, 2 pi] the series sum_{k >= 1} cos(kx)/k^2 has the sum g(x) = pi^2/6 - pi x/2 + x^2/4, a parabola with
g(0) = g(2 pi) = pi^2/6 = 1.645 and g(pi) = -pi^2/12 = -0.822. N3 enclosed the sum in the band around the partial sum
s_2(x) = cos x + cos(2x)/4 of half width t_2 = sum_{k > 2} 1/k^2 = pi^2/6 - 5/4 = 0.395. The figure shows the band,
s_2 and g. The parabola stays inside the band and touches its upper edge at 0 and 2 pi, where every cosine is 1. The
program checks g against the partial sum of 20000 terms, within the tail 1/20000, and that g lies in the band.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
T2 = PI * PI / 6 - 1.25


def g(x):
    return PI * PI / 6 - PI * x / 2 + x * x / 4


def s2(x):
    return math.cos(x) + math.cos(2 * x) / 4


assert round(T2, 3) == 0.395 and round(g(0), 3) == 1.645 and round(g(PI), 3) == -0.822
for i in range(41):
    x = 2 * PI * i / 40
    s = sum(math.cos(k * x) / (k * k) for k in range(1, 20001))
    assert abs(s - g(x)) < 1 / 20000
    assert abs(g(x) - s2(x)) <= T2 + 1e-12
assert abs(g(0) - (s2(0) + T2)) < 1e-12 and abs(g(2 * PI) - (s2(2 * PI) + T2)) < 1e-12

ALT = ("On the interval from 0 to 2 pi, a shaded band of half width 0.395 around the partial sum cos x + cos(2x)/4, "
       "drawn dashed. Inside the band runs the parabola pi^2/6 - pi x/2 + x^2/4, the sum of the whole series; it starts "
       "at pi^2/6 = 1.645, dips to -0.822 at pi and returns to 1.645 at 2 pi, touching the upper edge of the band at "
       "both ends.")


@figure("n8-fser-cosine-series", size=(3.9, 2.2), aspect="auto", alt=ALT)
def cosine_series(c):
    c.axes(0, 2 * PI + 0.2, -1.2, 1.9, xlabel="x", ylabel="", xticks=[PI, 2 * PI],
           xticklabels=[r"\pi", r"2\pi"], yticks=[-1, 1, PI * PI / 6], yticklabels=["-1", "1", r"\tfrac{\pi^2}{6}"],
           over=0.3, zero="0")
    xs = [2 * PI * i / 400 for i in range(401)]
    c.region([(x, s2(x) + T2) for x in xs] + [(x, s2(x) - T2) for x in reversed(xs)], color="series2", k=0.75)
    c.function(s2, 0, 2 * PI, n=400, color="series2", width=0.8, dash="dashed")
    c.function(g, 0, 2 * PI, n=400, color="series1", width=1.2)
    c.label((1.1, s2(1.1)), "s_2", pos="below left", size="scriptsize", color="series2", gap=3)
    c.label((4.3, g(4.3)), r"\tfrac{\pi^2}{6} - \tfrac{\pi x}{2} + \tfrac{x^2}{4}", pos="below right",
            size="scriptsize", color="series1", gap=5)
