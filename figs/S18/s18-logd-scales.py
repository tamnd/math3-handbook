"""S18, Chapter 7, fig:logd-scales (02-logd-definition.md).

Two scales: powers of 2 above (1/4 ... 16) and their exponents below (-2 ... 4). The number 10 stands above
log2 10 ~ 3.32.
"""
import math

from mhb.figlib import FULL, figure

EXP = list(range(-2, 5))
POW = {-2: r"\tfrac14", -1: r"\tfrac12", 0: "1", 1: "2", 2: "4", 3: "8", 4: "16"}
X = math.log2(10)
VAL = {-2: 0.25, -1: 0.5, 0: 1, 1: 2, 2: 4, 3: 8, 4: 16}
assert all(2.0 ** k == VAL[k] for k in EXP)
TOP, BOT = 1.0, 0.0


@figure("s18-logd-scales", size=(FULL, 1.2), aspect="auto", alt="Two horizontal scales, one above the other. The upper scale is labelled 2 to the x and carries the numbers one quarter, one half, 1, 2, 4, 8 and 16 at equal distances. The lower scale is labelled x and carries -2, -1, 0, 1, 2, 3 and 4 directly below them. Arrows point down from 8 to 3 and from one quarter to -2. The number 10 stands on the upper scale between 8 and 16, above 3.32 on the lower scale.")
def fig(c):
    for y in (TOP, BOT):
        c.path([(-2.5, y), (4.6, y)], color="ink", width=0.6)
    for k in EXP:
        c.tick((k, TOP))
        c.tick((k, BOT))
        c.label((k, TOP), POW[k], pos="above", size="footnotesize")
        c.label((k, BOT), str(k), pos="below", size="footnotesize")
    c.text((-2.9, TOP), "power $2^x$", pos="left", size="footnotesize")
    c.text((-2.9, BOT), "exponent $x$", pos="left", size="footnotesize")
    c.arrow((3, TOP - 0.08), (3, BOT + 0.1), color="accent")
    c.arrow((-2, TOP - 0.08), (-2, BOT + 0.1), color="accent")
    c.tick((X, TOP), color="accent")
    c.tick((X, BOT), color="accent")
    c.label((X, TOP), "10", pos="above", color="accent", size="footnotesize")
    c.label((X, BOT), "3.32", pos="below", color="accent", size="footnotesize")
    c.segment((X, TOP - 0.08), (X, BOT + 0.08), color="accent", dash="dotted")
