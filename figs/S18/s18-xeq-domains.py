"""S18, Chapter 9, fig:xeq-domains (04-xeq-log-equations.md).

y = log2(x(x-2)) has branches on x < 0 and x > 2; y = log2 x + log2(x-2) is only the right branch. The line y = 3
meets the right branch at x = 4 and the left branch at x = -2 (the false root).
"""
import math

from mhb.figlib import FULL, figure


def g(x):
    return math.log2(x * (x - 2))


assert g(4) == 3 and g(-2) == 3 and math.log2(4) + math.log2(4 - 2) == 3
L, R = -3.5, 5.5
E = math.sqrt(1 + 2 ** -3.5)  # x(x - 2) = 2^-3.5 at x = 1 +- E, where the curve reaches y = -3.5
assert abs(g(1 + E) + 3.5) < 1e-9


@figure("s18-xeq-domains", size=(FULL * 0.85, 2.3), aspect="auto", alt="Two curves that fall steeply towards the y-axis and the dotted line x = 2. The left branch, drawn dashed, lives on x less than 0 and rises to the left. The right branch, drawn solid, lives on x greater than 2 and rises to the right. The line y = 3 meets the right branch at x = 4, a solution, and the left branch at x = -2, a hollow point marked false root.")
def domains(c):
    c.axes(L, R, -3.5, 4.6, xticks=[-2, 2, 4], yticks=())
    c.function(g, 1 + E, R, n=401, color="series1")
    c.function(g, L, 1 - E, n=401, color="series2", dash="dashed")
    c.segment((2, -3.5), (2, 4.6), color="light", dash="dotted")
    c.segment((L, 3), (R, 3), color="muted", dash="dashed")
    c.label((1, 3), "y = 3", pos="above", color="muted", size="footnotesize")
    c.point((4, 3), color="ink", label=r"x = 4", pos="below right")
    c.point((-2, 3), color="series2", hollow=True, label=r"\text{false root}", pos="below left")
    c.label((R, 1.5), r"\log_2 x + \log_2(x - 2)", pos="left", color="series1", size="footnotesize")
    c.label((L, -1.5), r"\log_2\left(x(x - 2)\right)", pos="right", color="series2", size="footnotesize")
