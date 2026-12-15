"""S20, Chapter 6, fig:sig-telescope (05-sig-telescoping.md).

A number line from 0 to 9 with the values b_1, ..., b_5 = 2, 5, 4, 8, 7 as dots. Hops b_k -> b_{k+1} are drawn as
arrows at rising heights with their lengths 3, -1, 4, -1. A long arrow below goes from b_1 to b_5 with length 5.
"""
from mhb.figlib import FULL, figure

b = [2, 5, 4, 8, 7]
hops = [b[k + 1] - b[k] for k in range(4)]
assert hops == [3, -1, 4, -1] and sum(hops) == 5 == b[-1] - b[0]


@figure("s20-sig-telescope", size=(FULL * 0.9, 2.4), alt="A number line from 0 to 9. Dots mark b1 = 2, b2 = 5, b3 = 4, b4 = 8 and b5 = 7. Four arrows above the line hop from each dot to the next: plus 3, minus 1, plus 4, minus 1. One long arrow below the line goes from 2 to 7 and is labelled 5, the sum of the hops.")
def telescope(c):
    c.number_line(0, 9, 1, arrows="->")
    for k, x in enumerate(b):
        c.point((x, 0), color="accent", r=2.4)
    for k, x in enumerate(b):
        c.label((x, 0.15), f"b_{k + 1}", pos="above", size="footnotesize", color="accent")
    for k in range(4):
        y = 0.75 + 0.42 * k
        c.segment((b[k], 0.35), (b[k], y), color="light")
        c.arrow((b[k], y), (b[k + 1], y), color="ink")
        sign = "+" if hops[k] > 0 else ""
        c.label(((b[k] + b[k + 1]) / 2, y), f"{sign}{hops[k]}", pos="above", size="footnotesize")
    c.arrow((b[0], -0.85), (b[-1], -0.85), color="accent", width=1.4)
    c.label(((b[0] + b[-1]) / 2, -0.85), r"3 - 1 + 4 - 1 = 5 = b_5 - b_1", pos="below", size="small")
