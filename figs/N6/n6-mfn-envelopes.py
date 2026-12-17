"""N6, Chapter 4, fig:mfn-envelopes. A sequence that does not converge, with its lim sup and lim inf.

f_n(x) = (-1)^n (1 + 1/n) sin(pi x) on [0, 1] for n = 1, ..., 6. The even terms are 1.5, 1.25 and 1.167 times
sin(pi x) and decrease to sin(pi x); the odd terms are -2, -1.333 and -1.2 times sin(pi x) and increase to
-sin(pi x). So lim sup f_n = sin(pi x) and lim inf f_n = -sin(pi x), and the sequence converges only where
sin(pi x) = 0, at 0 and 1.

The program checks these facts on a grid, with the sup and inf of the tail n >= 200 as stand-ins for the limits.
"""

import math

from mhb.figlib import FULL, figure


def fn(n, x):
    return (-1) ** n * (1 + 1 / n) * math.sin(math.pi * x)


for i in range(1, 50):
    x = i / 50
    s = math.sin(math.pi * x)
    assert all(fn(n, x) > fn(n + 2, x) > s for n in (2, 4, 6))
    assert all(fn(n, x) < fn(n + 2, x) < -s for n in (1, 3, 5))
    tail = [fn(n, x) for n in range(200, 400)]
    assert abs(max(tail) - s) < 0.006 and abs(min(tail) + s) < 0.006

ALT = ("Six thin arches over the interval from 0 to 1: three above the axis, of heights 1.5, 1.25 and about 1.17, "
       "and three below, of depths 2, 1.33 and 1.2. A thick arch of height 1 is the lim sup and a thick arch of "
       "depth 1 is the lim inf. All curves meet at 0 and 1.")


@figure("n6-mfn-envelopes", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def envelopes(p):
    p.axes(0, 1.05, -2.1, 1.7, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-2, -1, 1], over=0.15)
    for n in range(1, 7):
        p.function(lambda x, n=n: fn(n, x), 0, 1, n=120, color="muted", width=0.5)
    p.function(lambda x: math.sin(math.pi * x), 0, 1, n=160, color="accent")
    p.function(lambda x: -math.sin(math.pi * x), 0, 1, n=160, color="accent", dash="dashed")
    p.label((0.5, 1.0), r"\limsup f_n", pos="below", size="footnotesize")
    p.label((0.5, -1.0), r"\liminf f_n", pos="above", size="footnotesize")
    p.label((0.5, 1.5), "f_2", pos="above", size="footnotesize")
    p.label((0.5, -2.0), "f_1", pos="below", size="footnotesize")
