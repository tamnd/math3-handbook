"""S18, Chapter 11, fig:lsc-count (04-lsc-earthquakes.md).

Rounded yearly numbers of earthquakes on the Earth by class of magnitude, on a logarithmic axis: about 1500 of
magnitude 5 to 5.9, 140 of 6 to 6.9, 14 of 7 to 7.9 and 1 of 8 or more. Each class has about 10 times fewer. Averages of 1990 to 2019 from the USGS catalogue (refs/usgs2026.yaml).
"""
import math

from mhb.figlib import FULL, figure

DATA = [(5.5, 1500), (6.5, 140), (7.5, 14), (8.5, 1)]
L = [math.log10(n) for _, n in DATA]
assert all(0.9 < a - b < 1.2 for a, b in zip(L, L[1:]))


@figure("s18-lsc-count", size=(FULL, 1.45), aspect="auto", alt="Four points on a graph with a logarithmic vertical axis marked 1, 10, 100 and 1000. The horizontal axis shows the classes of magnitude 5, 6, 7 and 8 or more. The points 1500, 140, 14 and 1 lie close to a straight line that falls one power of 10 per class.")
def fig(c):
    c.axes(5, 9, 0, 3.4, xlabel="M", ylabel="\\text{per year}", xticks=[5, 6, 7, 8, 9], yticks=[0, 1, 2, 3],
           yticklabels=["1", "10", "100", "1000"], origin=(5, 0), zero="", over=0.3)
    c.segment((5.5, L[0]), (8.5, L[0] - 3), color="muted", dash="dashed", width=0.5)
    for (m, n), y in zip(DATA, L):
        c.point((m, y), color="accent")
        c.label((m, y), str(n), pos="above right", size="scriptsize")
    c.view(4.5, 9.6, -0.5, 3.9)
