"""S18, Chapter 4, fig:expf-family (01-expf-definition.md).

y = b^x for b = 1.5, 2, 3, 5 on -2 <= x <= 2, cut at y = 6. All pass through (0, 1).
"""
import math

from mhb.figlib import FULL, figure

BASES = [(1.5, "muted"), (2, "accent"), (3, "ink"), (5, "accent")]
YM = 6.0
assert all(b ** 0 == 1 for b, _ in BASES)
# to the left of the y-axis the order turns round
assert 5 ** -1 < 3 ** -1 < 2 ** -1 < 1.5 ** -1
END = {b: min(2.0, math.log(YM) / math.log(b)) for b, _ in BASES}
assert abs(END[5] - 1.1133) < 1e-3 and END[1.5] == 2.0


@figure("s18-expf-family", size=(FULL, 2.2), aspect="auto", alt="Four rising curves y = b to the x for the bases 1.5, 2, 3 and 5, all through the point (0, 1). To the right of the y-axis the curve with base 5 is the steepest and the curve with base 1.5 the flattest. To the left of the y-axis the order turns round: the base 5 curve is the lowest.")
def family(c):
    c.axes(-2.2, 2.3, 0, 6.3, xticks=[-2, -1, 1, 2], yticks=[2, 3, 4, 5, 6])
    for b, col in BASES:
        c.function(lambda x, b=b: b ** x, -2.2, END[b], n=301, color=col)
    c.point((0, 1), color="ink", label="(0, 1)", pos="above left")
    c.label((END[5], 6), "5^x", pos="left", color="accent")
    c.label((END[3], 6), "3^x", pos="right", color="ink")
    c.label((2.0, 4), "2^x", pos="right", color="accent")
    c.label((2.0, 2.25), "1.5^x", pos="right", color="muted")
