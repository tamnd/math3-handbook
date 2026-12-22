"""N8, Chapter 7, fig:psum-sampling. A band-limited function, its samples and three terms of the sampling series.

f(x) = sum a_n sinc(x - n) with a_{-1} = 0.5, a_0 = 1, a_1 = -0.6 and a_2 = 0.8. The program checks that f takes these
values at the integers and is 0 at the others, and computes the integral over the band that defines sinc.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
SAMPLES = {-1: 0.5, 0: 1.0, 1: -0.6, 2: 0.8}


def sinc(u):
    return 1.0 if abs(u) < 1e-12 else math.sin(PI * u) / (PI * u)


def f(x):
    return sum(a * sinc(x - n) for n, a in SAMPLES.items())


for n in range(-8, 9):
    assert abs(f(n) - SAMPLES.get(n, 0)) < 1e-12
M = 4000
for u in (0.3, 1.0, 2.7):
    assert abs(sum(math.cos(2 * PI * u * (-0.5 + (j + 0.5) / M)) for j in range(M)) / M - sinc(u)) < 1e-6

ALT = ("Graphs over the interval from -4 to 5. The solid curve goes through the dots of its samples: 0.5 at -1, 1 at "
       "0, -0.6 at 1, 0.8 at 2, and 0 at the other integers. Three dashed curves are waves with one main bump each: "
       "of height 1 at 0, of height -0.6 at 1, and of height 0.8 at 2. Each is 0 at every other integer.")


@figure("n8-psum-sampling", size=(FULL * 0.9, 2.3), aspect="auto", alt=ALT)
def sampling(c):
    c.axes(-4, 5, -0.95, 1.3, xlabel="x", ylabel="", xticks=list(range(-4, 6)), yticks=[-0.5, 0, 0.5, 1], over=0.2,
           zero="", origin=(-4.0, -0.95))
    c.segment((-4, 0), (5, 0), color="muted", width=0.4)
    for n, col in ((0, "series2"), (1, "series3"), (2, "series4")):
        c.function(lambda x, n=n: SAMPLES[n] * sinc(x - n), -4, 5, n=450, color=col, width=0.7, dash="dashed")
    c.function(f, -4, 5, n=450, color="series1", width=1.1)
    for n in range(-4, 6):
        c.point((n, SAMPLES.get(n, 0)), r=1.6)
    c.label((2.45, f(2.45)), "f", pos="above right", size="scriptsize", color="series1", gap=3)
