"""S18, Chapter 7, fig:logd-machines (02-logd-definition.md).

Two machines in a row undo each other. (a) 3 -> [2 to the power] -> 8 -> [log2] -> 3. (b) 10 -> [log2] -> 3.32
-> [2 to the power] -> 10.
"""
import math

from mhb.figlib import FULL, figure

assert 2 ** 3 == 8 and math.log2(8) == 3
L = math.log2(10)
assert abs(L - 3.32) < 0.005 and abs(2 ** L - 10) < 1e-12

XS = [0.0, 4.0, 8.0, 12.0]  # the numbers; the boxes sit halfway between them


def chain(c, values, boxes):
    for i, v in enumerate(values):
        c.label((XS[i], 0), v, pos="center", size="small")
    for i, name in enumerate(boxes):
        m = (XS[i] + XS[i + 1]) / 2
        c.rounded_rect(m - 0.8, -0.35, m + 0.8, 0.35, 0.1, color="accent", width=0.8)
        c.label((m, 0), name, pos="center", size="footnotesize", color="accent")
        c.arrow((XS[i] + 0.7, 0), (m - 0.85, 0), color="ink")
        c.arrow((m + 0.85, 0), (XS[i + 1] - 0.7, 0), color="ink")
    c.view(-0.8, 12.8, -0.5, 0.5)


@figure("s18-logd-machines", size=(FULL, 1.1), panels=2, share=False, aspect="auto", alt="Two chains of boxes side by side. Left: the number 3 goes into a box labelled 2 to the power, 8 comes out, goes into a box labelled log base 2, and 3 comes out. Right: 10 goes into the box log base 2, about 3.32 comes out, goes into the box 2 to the power, and 10 comes out.")
def fig(a, b):
    chain(a, ["3", "8", "3"], [r"2^{(\cdot)}", r"\log_2"])
    a.caption = "power first"
    chain(b, ["10", "3.32", "10"], [r"\log_2", r"2^{(\cdot)}"])
    b.caption = "logarithm first"
