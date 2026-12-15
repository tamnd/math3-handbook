"""S18, Chapter 10, fig:hlf-dice (05-hlf-semi-log.md).

The counts of dice after the throws 0..12 at the heights log10 N, on a semi-log grid from 10 to 300; the trend line
through (0, 2.30) and (12, 1.33); dashed marks of one halving, from 200 to 100, over 3.7 throws.
"""
import math

from mhb.figlib import FULL, figure

N = [200, 166, 141, 118, 99, 80, 69, 57, 45, 38, 33, 26, 21]
PTS = [(n, math.log10(v)) for n, v in enumerate(N)]
M = (1.33 - 2.30) / 12
LINE = lambda n: 2.30 + M * n
assert max(abs(y - LINE(n)) for n, y in PTS) < 0.04
HALF = math.log10(2) / -M
assert 3.6 < HALF < 3.8
GRID = sorted(math.log10(d * 10 ** k) for k in (1, 2) for d in range(1, 10) if d * 10 ** k <= 300)


@figure("s18-hlf-dice", size=(FULL * 0.85, 2.4), aspect="auto", alt="A semi-log graph with throws 0 to 12 across and the number of dice from 10 to 300 up, with numbered lines at 10, 20, 50, 100 and 200. Thirteen dots fall from 200 to 21 close to a straight trend line. Dashed lines show that the line falls from 200 to 100 in about 3.7 throws.")
def fig(c):
    for y in GRID:
        c.segment((0, y), (12.6, y), color="light", width=0.3)
    c.axes(0, 12.6, 1.0, 2.5, xlabel=r"\text{throws}", ylabel=r"\text{dice}", xticks=list(range(0, 13, 2)),
           yticks=[1.0, math.log10(20), math.log10(50), 2.0, math.log10(200)],
           yticklabels=["10", "20", "50", "100", "200"], origin=(0, 1.0), zero="")
    c.function(LINE, 0, 12.5, color="series1")
    c.points(PTS, color="series1", r=1.5)
    c.segment((0, 2.0), (HALF, 2.0), color="series2", dash="dashed")
    c.segment((HALF, 2.0), (HALF, 1.0), color="series2", dash="dashed")
    c.label((HALF, 1.0), "3.7", pos="above right", size="footnotesize", color="series2", math=False)
