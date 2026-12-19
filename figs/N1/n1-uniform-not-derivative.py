"""N1, Chapter 14, fig:fs-uniform-not-derivative. Uniform convergence of functions says nothing about their slopes.

(a) f_n(x) = sin(nx)/n on [0, pi] for n = 4 and n = 16, inside the band of height 1/n around 0. Since |sin| <= 1,
|f_n(x)| <= 1/n, so f_n -> 0 uniformly. (b) The derivatives f_n'(x) = cos(nx) for the same n. They swing between -1
and 1 for every n, and f_n'(0) = 1 while the limit 0 has derivative 0. The program checks the bounds on a grid.
"""

import math

from mhb.figlib import FULL, figure, style

GRID = [math.pi * i / 2000 for i in range(2001)]
for n in (4, 16):
    assert max(abs(math.sin(n * x) / n) for x in GRID) <= 1 / n + 1e-15
    assert abs(max(math.sin(n * x) / n for x in GRID) - 1 / n) < 1e-5
    assert math.cos(n * 0) == 1 and min(math.cos(n * x) for x in GRID) < -0.999


@figure("n1-uniform-not-derivative", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt="Left: two small sine waves near the x-axis from 0 to pi; the one with more waves is also flatter. Right: the two cosine waves of the slopes, both swinging between -1 and 1.")
def slopes(a, b):
    a.axes(0, 3.4, -0.32, 0.32, xlabel="x", ylabel="", xticks=[math.pi], yticks=[-0.25, 0.25],
           xticklabels=[""], yticklabels=[r"-\tfrac14", r"\tfrac14"])
    a.label((math.pi, 0), r"\pi", pos="below right", size="footnotesize", gap=2.6)
    a.region([(0, -0.25), (math.pi, -0.25), (math.pi, 0.25), (0, 0.25)], color="accent", k=0.88)
    a.function(lambda x: math.sin(4 * x) / 4, 0, math.pi, n=300, color="accent", dash="dashed")
    a.function(lambda x: math.sin(16 * x) / 16, 0, math.pi, n=600, color="accent")
    a.label((math.pi / 8, 0.25), "f_4", pos="above right")
    a.caption = r"$\sin(nx)/n$, $n = 4, 16$"
    b.axes(0, 3.4, -1.2, 1.25, xlabel="x", ylabel="", xticks=[math.pi], yticks=[-1, 1], xticklabels=[""])
    b.label((math.pi, 0), r"\pi", pos="below right", size="footnotesize", gap=2.6)
    b.function(lambda x: math.cos(4 * x), 0, math.pi, n=300, color="accent", dash="dashed")
    b.function(lambda x: math.cos(16 * x), 0, math.pi, n=600, color="accent")
    b.point((0, 1))
    b.caption = r"$\cos(nx)$: no limit"
