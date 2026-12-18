"""N6, Chapter 8, fig:lsp-opening. Three sizes of one function.

The function is f = 2 on [0, 1/4] and f = 1 on (1/4, 1]. Left: the region under |f|, of area ||f||_1 = 1.25. Middle:
the region under f^2, of area 7/4, so ||f||_2 = sqrt(7/4), about 1.32. Right: the graph of f with its height
||f||_inf = 2 marked by a dashed line.

The program checks the three numbers on a grid of 4000 points.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 2.0 if x <= 0.25 else 1.0


N = 4000
MID = [(i + 0.5) / N for i in range(N)]
L1 = sum(abs(f(x)) for x in MID) / N
L2SQ = sum(f(x) ** 2 for x in MID) / N
assert abs(L1 - 1.25) < 1e-9 and abs(L2SQ - 1.75) < 1e-9
assert abs(math.sqrt(L2SQ) - 1.3229) < 1e-4 and max(map(f, MID)) == 2.0

STEP = [(0, 0), (0, 2), (0.25, 2), (0.25, 1), (1, 1), (1, 0)]
SQUARE = [(0, 0), (0, 4), (0.25, 4), (0.25, 1), (1, 1), (1, 0)]

ALT = ("Three panels with one step function on the interval from 0 to 1, of height 2 on the first quarter and 1 after "
       "it. Left: the region under it is shaded, with area 1.25. Middle: the region under its square, of height 4 on "
       "the first quarter and 1 after it, is shaded, with area 7/4. Right: the graph with a dashed line at the height "
       "2.")


@figure("n6-lsp-opening", size=(FULL * 0.95, 1.6), panels=3, share=False, aspect="auto", alt=ALT)
def opening(a, b, c):
    a.axes(0, 1.1, 0, 2.4, xlabel="x", ylabel="", xticks=[0.25, 1], xticklabels=["1/4", "1"], yticks=[1, 2],
           over=0.12)
    a.region(STEP, color="accent", k=0.8)
    a.path(STEP[1:-1], color="accent", width=1.2)
    a.label((0.6, 0.5), r"\text{area } 1.25", pos="center", size="footnotesize")
    a.caption = r"$\lVert f \rVert_1$"
    b.axes(0, 1.1, 0, 4.6, xlabel="x", ylabel="", xticks=[0.25, 1], xticklabels=["1/4", "1"], yticks=[1, 4],
           over=0.2)
    b.region(SQUARE, color="accent", k=0.8)
    b.path(SQUARE[1:-1], color="accent", width=1.2)
    b.label((0.6, 0.5), r"\text{area } \tfrac74", pos="center", size="footnotesize")
    b.caption = r"$\lVert f \rVert_2^2$"
    c.axes(0, 1.1, 0, 2.4, xlabel="x", ylabel="", xticks=[0.25, 1], xticklabels=["1/4", "1"], yticks=[1, 2],
           over=0.12)
    c.helper((0, 2), (1.05, 2))
    c.path(STEP[1:-1], color="accent", width=1.2)
    c.label((0.6, 2), r"\text{height } 2", pos="above", size="footnotesize")
    c.caption = r"$\lVert f \rVert_\infty$"
