"""N9, Chapter 11, fig:pfs-opening. The symbols 4 pi^2 xi^2 + q of -d^2/dx^2 + q and their reciprocals, q = 1, 0, -1.

The program checks the zeros +-1/(2 pi) of the symbol for q = -1 and that no other symbol is negative.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import fmt


def symbol(q, xi):
    return 4 * math.pi ** 2 * xi * xi + q


Z = 1 / (2 * math.pi)
assert abs(symbol(-1, Z)) < 1e-12 and f"{Z:.3f}" == "0.159"
assert all(symbol(q, i / 1000) >= 0 for q in (0, 1) for i in range(-400, 401))
SPLIT = math.sqrt((1 / 4 + 1) / (4 * math.pi ** 2)), math.sqrt((1 - 1 / 4) / (4 * math.pi ** 2))
assert abs(1 / symbol(-1, SPLIT[0]) - 4) < 1e-9 and abs(1 / symbol(-1, SPLIT[1]) + 4) < 1e-9

ALT = ("Two panels over xi from -0.35 to 0.35. (a) Three equal parabolas, one above the other, with the lowest points "
       "1, 0 and -1. The lowest one crosses the axis at xi = -0.159 and xi = 0.159. (b) The reciprocals. For q = 1 "
       "it is a low bump with the top 1. For q = 0 both arms go up to infinity at 0. For q = -1 there are vertical "
       "dashed lines at -0.159 and 0.159, and the curve goes to minus infinity between them and to plus infinity "
       "outside.")
STYLE = ((1, "series1", "solid"), (0, "ink", "dashed"), (-1, "series2", "solid"))


@figure("n9-pfs-opening", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def draw(left, right):
    m, ticks, names = 0.35, [-Z, Z], [r"-\frac{1}{2\pi}", r"\frac{1}{2\pi}"]
    left.axes(-m, m, -1.8, 4, xlabel=r"\xi", ylabel="", xticks=ticks, xticklabels=names, yticks=[1, -1], zero="",
              over=0.03, bare=("y1", "y-1", f"x{fmt(Z)}", f"x{fmt(-Z)}"))
    left.label((-Z, 0), names[0], pos="below left", size="footnotesize")
    left.label((Z, 0), names[1], pos="below right", size="footnotesize")
    for q, color, dash in STYLE:
        end = min(m, math.sqrt((4 - q) / (4 * math.pi ** 2)))
        left.function(lambda x, q=q: symbol(q, x), -end, end, n=160, color=color, width=1.3, dash=dash)
        left.label((0, q), f"q = {q}", pos="below right", size="footnotesize", color=color, gap=5)
        if q:
            left.label((0, q), str(q), pos="above left", size="footnotesize", gap=3)
    left.caption = r"$4\pi^2\xi^2 + q$"
    right.axes(-m, m, -4, 4, xlabel=r"\xi", ylabel="", xticks=ticks, xticklabels=names, yticks=[1, -1], zero="",
               over=0.03, halo=True, bare=("y1", "y-1"))
    for z in ticks:
        right.helper((z, -4), (z, 4))
    right.function(lambda x: 1 / symbol(1, x), -m, m, n=160, color="series1", width=1.3)
    cut = 1 / (4 * math.pi)
    for s in (1, -1):
        far = [cut + (m - cut) * i / 160 for i in range(161)]
        right.path([(s * x, 1 / symbol(0, x)) for x in far], color="ink", width=1.3, dash="dashed")
        arm = [SPLIT[0] + (m - SPLIT[0]) * (i / 160) ** 2 for i in range(161)]
        right.path([(s * x, 1 / symbol(-1, x)) for x in arm], color="series2", width=1.3)
    right.function(lambda x: 1 / symbol(-1, x), -SPLIT[1], SPLIT[1], n=240, color="series2", width=1.3)
    right.label((0, 1), "1", pos="above left", size="footnotesize", gap=3)
    right.label((0, -1), "-1", pos="below left", size="footnotesize", gap=3)
    right.label((0, 0.4), "q = 1", pos="right", size="footnotesize", color="series1", gap=2.5)
    right.label((0, -3.3), "q = -1", pos="right", size="footnotesize", color="series2", gap=2)
    right.caption = r"$1/(4\pi^2\xi^2 + q)$"
