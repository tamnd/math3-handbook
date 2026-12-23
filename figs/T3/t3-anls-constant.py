"""T3, Chapter 10, fig:anls-constant. The best constant for the 32 fractions with denominators up to 10 and N <= 200.

The program checks the values 32, 81.394, 137.046 and 228.537 for N = 1, 50, 100 and 200, and that the constant is
between max(N, 32) and N + 89."""

from _anls import best_constant, farey
from mhb.figlib import FULL, figure

F = farey(10)
NS = list(range(1, 201))
BEST = [best_constant(F, N) for N in NS]
for N, v in ((1, 32), (50, 81.394), (100, 137.046), (200, 228.537)):
    assert abs(BEST[N - 1] - v) < 1e-3
assert all(max(N, 32) - 1e-6 <= b <= N + 89 for N, b in zip(NS, BEST))
PI = 3.141592653589793
ALT = ("Four rising curves for N from 1 to 200. The solid curve of the best constant starts at 32 and ends at 229. Two parallel "
       "lines, dashed and dotted, lie above it, from 90 to 289 and from 101 to 300. The fourth line, with dashes and dots, is "
       "steeper and leaves the picture at the height 400 near N = 99.")


@figure("t3-anls-constant", size=(FULL * 0.85, 2.8), aspect="auto", alt=ALT)
def constant(c):
    c.axes(0, 200, 0, 400, xlabel="N", ylabel=r"\Delta", xticks=[50, 100, 150, 200], yticks=[100, 200, 300, 400], origin=(0, 0),
           over=8, zero="0")
    end = (400 - 90) / PI
    c.curve([(0, 90), (end, 400)], color="series4", dash="dash dot", width=1.2)
    c.curve([(1, 101), (200, 300)], color="series3", dash="dotted", width=1.6)
    c.curve([(1, 90), (200, 289)], color="series2", dash="dashed", width=1.2)
    c.curve(list(zip(NS, BEST)), color="series1", width=1.2)
    c.label((70, 90 + 70 * PI), r"\pi N + 90", pos="above left", size="small", color="series4")
    c.label((150, 250), "N + 100", pos="above left", size="small", color="series3")
    c.label((150, 239), "N + 89", pos="below right", size="small", color="series2", gap=4)
    c.label((125, BEST[124]), r"\text{best constant}", pos="below right", size="small", color="series1")
