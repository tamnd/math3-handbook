"""S18, Chapter 5, fig:cmpd-car (05-cmpd-depreciation.md).

A car of 20000: points 20000 * 0.85^t for t = 0..12 against the line 20000 - 2000t. One unit stands for 2000.
"""
from mhb.figlib import FULL, figure

U = 2000
V = [20000 * 0.85 ** t for t in range(13)]
lin = [20000 - 2000 * t for t in range(11)]
assert [round(v, 2) for v in V[:4]] == [20000, 17000, 14450, 12282.5] and round(V[12], 2) == 2844.84
assert all(lin[t] > V[t] for t in range(1, 7)) and all(lin[t] < V[t] for t in range(7, 11))


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-cmpd-car", size=(FULL * 0.9, 2.7), alt="Points for the value of a car start at 20000 and fall by 15 percent each year, in smaller and smaller drops, to about 2845 after 12 years. A straight line falls by 2000 each year and reaches 0 after 10 years. The line lies above the points from year 1 to year 6 and below them from year 7.")
def car(c):
    halo_axes(c, 0, 12.8, 0, 10.6, xlabel="t", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=[2, 4, 6, 8, 10],
                 yticklabels=["4000", "8000", "12000", "16000", "20000"])
    c.segment((0, 10), (10, 0), color="series2")
    c.points([(t, V[t] / U) for t in range(13)], color="series1")
    c.label((12, V[12] / U), "2844.84", pos="below", size="footnotesize", color="series1")
    c.label((8, 2), r"\text{linear}", pos="below left", color="series2", size="footnotesize")
    c.label((4, V[4] / U), r"\text{15 \% a year}", pos="below left", color="series1", size="footnotesize")
