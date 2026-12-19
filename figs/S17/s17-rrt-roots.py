"""S17, Chapter 9, fig:rrt-roots (04-rrt-irrational.md).

(a) y = x^2 - n for n = 2, 3, 4, 5: the roots +-sqrt(n) are integers only for n = 4.
(b) y = x^3 - 2: the candidates +-1, +-2 give -1, -3, 6, -10, so the root cbrt(2) = 1.2599... is irrational.
"""
from math import sqrt

from mhb.figlib import FULL, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

cols = {2: "series1", 3: "series2", 4: "series3", 5: "series4"}
assert [n for n in cols if int(sqrt(n)) ** 2 == n] == [4]
g = lambda x: x**3 - 2
assert [g(d) for d in (1, -1, 2, -2)] == [-1, -3, 6, -10]
cr = 2 ** (1 / 3)
assert 1 < cr < 2 and abs(g(cr)) < 1e-12


@figure("s17-rrt-roots", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt="Two panels. On the left, four parabolas y equals x squared minus n for n from 2 to 5; only the one for n equals 4 crosses the x-axis at whole numbers, minus 2 and 2. On the right, the graph of x cubed minus 2 crosses the x-axis once, between 1 and 2, at the cube root of 2.")
def roots(a, b):
    _n = len(a.items)
    a.axes(-2.8, 2.8, -5.5, 3.5, xticks=[-2, -1, 1, 2], yticks=[-4, -2, 2], grid=True)
    halo_ticks(a, _n)
    for n, col in cols.items():
        x1 = sqrt(n + 3.5)
        a.function(lambda x, n=n: x * x - n, -min(2.75, x1), min(2.75, x1), color=col, ymax=6)
    for s in (2, -2):
        a.point((s, 0), color="ink", r=2.0)
    a.label((-2.6, -2.0), "n = 2", pos="right", size="scriptsize", color="series1")
    a.label((-2.6, -2.8), "n = 3", pos="right", size="scriptsize", color="series2")
    a.label((-2.6, -3.6), "n = 4", pos="right", size="scriptsize", color="series3")
    a.label((-2.6, -4.4), "n = 5", pos="right", size="scriptsize", color="series4")
    b.axes(-2.3, 2.3, -11.5, 7, xticks=[-2, -1, 1, 2], yticks=[-10, -5, 5], grid=True,
           xticklabels=["-2", "-1", "", "2"])
    b.label((1, 0), "1", pos="above left", size="footnotesize", gap=2.6)
    b.function(g, -2.07, 2.07, color="series1", ymax=11.5)
    for d in (1, -1, 2, -2):
        b.point((d, g(d)), color="series2", r=2.0)
    b.point((cr, 0), color="ink", r=2.2)
    b.label((cr, 0), "\\sqrt[3]{2}", pos="below right", size="footnotesize")
    a.caption = "$x^2 - n$"
    b.caption = "$x^3 - 2$"
