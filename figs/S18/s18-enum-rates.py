"""S18, Chapter 6, fig:enum-rates (03-enum-continuous.md).

The growth in one year of a sum at 5 %, compounded n = 1, 2, 4, 12, 365 times and continuously. The bars show the
growth above 5 %, and the axis is labelled in percent.
"""
import math

from mhb.figlib import FULL, figure

NS = [1, 2, 4, 12, 365]
g = [100 * ((1 + 0.05 / n) ** n - 1) for n in NS] + [100 * (math.exp(0.05) - 1)]
assert [round(x, 3) for x in g] == [5.0, 5.062, 5.095, 5.116, 5.127, 5.127]
assert all(g[i] < g[i + 1] for i in range(5))
S = 20  # one percentage point is 20 units of height


@figure("s18-enum-rates", size=(FULL * 0.85, 2.2), aspect="auto", alt="Six bars for the growth in one year: 5 % when the interest is paid once, 5.0625 % twice, 5.095 % four times, 5.116 % monthly, 5.127 % daily and 5.127 % continuously. The vertical axis starts at 5 %. A dashed line at 5.127 % marks the top.")
def fig(c):
    c.axes(0, 6.6, 0, 2.9, xlabel="", ylabel=r"\text{growth}", origin=(0, 0), zero="",
           xticks=[1, 2, 3, 4, 5, 6], xticklabels=["1", "2", "4", "12", "365", r"\text{cont.}"],
           yticks=[0, 1, 2], yticklabels=[r"5\,\%", r"5.05\,\%", r"5.10\,\%"])
    top = (g[-1] - 5) * S
    c.segment((0, top), (6.6, top), color="muted", dash="dashed")
    c.label((6.6, top), r"5.127\,\%", pos="above left", color="muted", size="scriptsize")
    for i, x in enumerate(g, start=1):
        h = (x - 5) * S
        if h > 0:
            c.region([(i - 0.3, 0), (i + 0.3, 0), (i + 0.3, h), (i - 0.3, h)], color="accent", k=0.55, edge="accent")
    c.segment((0.7, 0), (1.3, 0), color="accent", width=1.6)
