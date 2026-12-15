"""S9, Chapter 5, fig:dnl-three-tools. One problem with three tools: 5 notebooks cost 35; what do 8 notebooks cost?
(a) Bars: 5 boxes are 35, so a box is 7, and 8 boxes are 56. (b) A ratio table: divide by 5, then multiply by 8.
(c) A double number line with 1, 5 and 8 notebooks."""

from mhb.figlib import FULL, figure
from _s9 import double_line, ratio_bars, ratio_table

N, P, M = 5, 35, 8


@figure("s9-dnl-three-tools", size=(FULL, 1.6), panels=3, ratios=(1.25, 1.0, 1.15), share=False, alt="Three ways to find the price of 8 notebooks when 5 cost 35: a bar of 8 boxes of 7, a ratio table 5, 1, 8 over 35, 7, 56, and a double number line.")
def three_tools(a, b, c):
    assert P % N == 0
    u = P // N
    ratio_bars(a, [("5", N), ("8", M)], unit=0.42, h=0.5, gap=0.35, unit_label="", totals=[str(N * u), str(M * u)])
    a.caption = f"bars: a box is {u}"
    ratio_table(b, ["books", "price"], [(N, P), (1, u), (M, M * u)], cell=(0.8, 0.6), name_w=1.3, marked=(2,),
                ops_top=[(0, 1, r"\div 5"), (1, 2, r"\times 8")])
    b.caption = "a ratio table"
    double_line(c, [0, 1, N, M], [0, u, P, M * u], length=4.4, names=("books", "price"), marked=(3,),
                gap=1.3, size="small")
    c.caption = "a double number line"
    assert M * u == 56
