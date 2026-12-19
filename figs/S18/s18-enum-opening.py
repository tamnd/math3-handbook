"""S18, Chapter 6, fig:enum-opening (index.md).

One coin at 100 % a year. (a) Bars of (1 + 1/n)^n for n = 1, 2, 4, 12, 365. (b) The points (n, (1 + 1/n)^n) for
n = 1..40 below the dashed line y = e.
"""
import math

from mhb.figlib import FULL, figure

NS = [1, 2, 4, 12, 365]
amt = {n: (1 + 1 / n) ** n for n in NS}
assert [round(amt[n], 3) for n in NS] == [2.0, 2.25, 2.441, 2.613, 2.715]
pts = [(n, (1 + 1 / n) ** n) for n in range(1, 41)]
assert all(p[1] < math.e for p in pts) and all(pts[i][1] < pts[i + 1][1] for i in range(39))


@figure("s18-enum-opening", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt="Left: five bars for the amount after one year when the interest is added 1, 2, 4, 12 and 365 times: 2, 2.25, 2.441, 2.613 and 2.715. Right: forty points for n = 1 to 40 that rise quickly and then level off below a dashed line at 2.718.")
def opening(a, b):
    a.axes(0, 5.6, 0, 3.1, xlabel=r"n", ylabel=r"\text{amount}", xticks=[1, 2, 3, 4, 5],
           xticklabels=["1", "2", "4", "12", "365"], yticks=[1, 2, 3])
    for i, n in enumerate(NS, start=1):
        h = amt[n]
        a.region([(i - 0.3, 0), (i + 0.3, 0), (i + 0.3, h), (i - 0.3, h)], color="accent", k=0.55, edge="accent")
        a.label((i, h), f"{h:.3f}".rstrip("0").rstrip("."), pos="above", size="scriptsize",
                halo=True)  # the dashed line y = e runs through these labels
    a.segment((0, math.e), (5.6, math.e), color="muted", dash="dashed")
    a.caption = "the amount after one year"
    b.axes(0, 41, 0, 3.1, xlabel=r"n", ylabel="", xticks=[10, 20, 30, 40], yticks=[1, 2, 3])
    b.segment((0, math.e), (41, math.e), color="muted", dash="dashed")
    b.label((41, math.e), r"2.718\ldots", pos="above left", size="scriptsize", color="muted")
    b.points(pts, color="accent", r=1.2)
    b.caption = r"$n = 1, \dots, 40$"
