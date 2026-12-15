"""S13, Chapter 1, fig:ask-opening. How the 30 pupils of Mai's class get to school, as a bar graph."""

from mhb.figlib import figure
from _s13 import histogram, plane

WAYS = [("walk", 12), ("bus", 8), ("bicycle", 6), ("car", 4)]


@figure("s13-ask-opening", size=(3.6, 2.4), alt="A bar graph with four bars: walk 12, bus 8, bicycle 6 and car 4. The scale for the number of pupils goes from 0 to 14 in steps of 2.")
def opening(c):
    assert sum(n for _, n in WAYS) == 30
    P = plane(c, 0, 8, 0, 14, ux=0.38, uy=0.13, xstep=8, ystep=2, numbers=False, names=("", "pupils"))
    for k in range(0, 15, 2):
        if k:
            c.label(P((0, k)), str(k), pos="left", size="scriptsize", gap=2)
    for i, (name, n) in enumerate(WAYS):
        histogram(c, P, [2 * i + 0.4, 2 * i + 1.6], [n], labels=True)
        c.text(P((2 * i + 1, 0)), name, pos="below", size="footnotesize", gap=2)
