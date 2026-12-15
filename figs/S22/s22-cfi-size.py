"""S22, Chapter 9, fig:cfi-size (04-cfi-size.md).

The sample size n = (1.96 / (2m))^2 that guarantees a 95% margin of error at most m for every p, rounded up, for m
from 1% to 10%. Marked: m = 1% needs 9604, m = 3% needs 1068 and m = 5% needs 385. The curve is drawn with m in
percent and n in thousands.
"""
import math

from mhb.figlib import FULL, figure


def need(m):
    return (1.96 / (2 * m)) ** 2


assert [math.ceil(need(m)) for m in (0.01, 0.03, 0.05)] == [9604, 1068, 385]
MARKS = [(1, 9604), (3, 1068), (5, 385)]


@figure("s22-cfi-size", size=(FULL, 2.1), aspect="auto", alt="A decreasing curve of the needed sample size against the margin of error from 1% to 10%. It falls steeply from 9604 at 1% to 1068 at 3% and 385 at 5%, and then flattens near 100 at 10%.")
def size(c):
    c.axes(0, 10.5, 0, 10.5, xticks=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
           xticklabels=[f"{k}\\%" for k in range(1, 11)],
           yticks=[2, 4, 6, 8, 10], yticklabels=["2000", "4000", "6000", "8000", "10000"],
           xlabel="m", ylabel="n", origin=(0, 0), zero="", over=0.3)
    c.function(lambda x: need(x / 100) / 1000, 0.95, 10, n=300, color="accent", width=1.2)
    for x, n in MARKS:
        y = n / 1000
        c.segment((x, 0), (x, y), color="muted", dash="dashed")
        c.point((x, y), color="ink", r=2.0)
        c.label((x, y), str(n), pos="above right", size="footnotesize", math=False)
