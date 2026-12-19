"""S17, Chapter 12, fig:sgn-multiplicity (02-sgn-polynomial.md).

(a) y = (x + 1)^2 (x - 2): no sign change at -1 (even power), the graph touches the axis.
(b) y = (x + 1)^3 (x - 2): sign change at -1 (odd power), the graph crosses.
"""
from mhb.figlib import FULL, figure

f = lambda x: (x + 1) ** 2 * (x - 2)
g = lambda x: (x + 1) ** 3 * (x - 2)
assert f(-1.5) < 0 and f(0) < 0 and f(3) > 0
assert g(-1.5) > 0 and g(0) < 0 and g(3) > 0
assert abs(f(-2.2) + 6.048) < 1e-9 and f(2.6) < 8


@figure("s17-sgn-multiplicity", size=(FULL, 2.4), panels=2, aspect="auto", share=False, alt="Two panels. On the left, the graph of x plus 1 squared times x minus 2 touches the x-axis at minus 1 and stays below it, then crosses at 2. On the right, the graph of x plus 1 cubed times x minus 2 crosses the x-axis at minus 1 and again at 2.")
def multiplicity(a, b):
    a.axes(-2.4, 2.8, -7, 8, xticks=[-2, -1, 1, 2], yticks=[-6, -3, 3, 6], grid=True, xticklabels=["-2", "-1", "1", ""])
    a.function(f, -2.2, 2.6, color="series1", ymax=8)
    b.axes(-2.4, 2.8, -9, 9, xticks=[-2, -1, 1, 2], yticks=[-8, -4, 4, 8], grid=True, xticklabels=["-2", "", "1", ""],
           yticklabels=["-8", "-4", "4", ""], zero="")
    b.label((0, 0), "0", pos="above left", size="footnotesize", gap=2.6)
    b.label((-1, 0), "-1", pos="above", size="footnotesize", gap=2.6)
    b.function(g, -2.15, 2.25, color="series1", ymax=9)
    for p in (a, b):
        p.label((2, 0), "2", pos="below right", size="footnotesize", gap=2.6)
        p.point((-1, 0), color="ink", r=2.0)
        p.point((2, 0), color="ink", r=2.0)
    a.caption = "$(x + 1)^2(x - 2)$"
    b.caption = "$(x + 1)^3(x - 2)$"
