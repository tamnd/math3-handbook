"""S22, Chapter 11, fig:mis-axis.

Invented data: the sales of a shop in four years, 52, 53, 54 and 55 thousand items. The left panel draws the bars
from 0; the right panel cuts the axis at 51, so the last bar looks 4 times as tall as the first, though the sales
grew by (55 - 52)/52 = 5.8%.
"""
from mhb.figlib import HALF, figure

V = [52, 53, 54, 55]
CUT = 51
assert (V[-1] - CUT) / (V[0] - CUT) == 4 and round(100 * (V[-1] - V[0]) / V[0], 1) == 5.8


def draw(c, base, top, ticks):
    c.axes(0, 4.8, base, top, xlabel="", ylabel="", xticks=[1, 2, 3, 4], xticklabels=["1", "2", "3", "4"],
           yticks=ticks, origin=(0, base), zero="")
    for i, v in enumerate(V, start=1):
        c.polygon([(i - 0.3, base), (i + 0.3, base), (i + 0.3, v), (i - 0.3, v)], fill="light", color="accent",
                  width=0.7)


@figure("s22-mis-axis", size=(2 * HALF, 2.0), panels=2, aspect="auto", alt="Two bar charts of the same sales: 52, 53, 54 and 55 thousand. On the left the axis starts at 0 and the four bars look almost equal. On the right the axis starts at 51 and the last bar looks four times as tall as the first.")
def axis(a, b):
    draw(a, 0, 62, [0, 20, 40, 60])
    draw(b, CUT, 55.8, [51, 52, 53, 54, 55])
