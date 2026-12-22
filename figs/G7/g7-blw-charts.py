"""G7, Chapter 9, fig:blw-charts. The lines y = cx in the plane and in the two charts of the blow-up.

In the first chart y = x y_1, and the line y = cx is y_1 = c. In the second chart x = x_1 y, and it is x_1 = 1/c. The program
checks this with fractions at some points of each line.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, style

SLOPES = [F(-2), F(-1), F(-1, 2), F(1, 2), F(1), F(2)]
for c in SLOPES:
    for x in (F(1), F(-2), F(3, 7)):
        y = c * x
        assert y / x == c and x / y == 1 / c

R = 2.4
ALT = ("Three panels. Left: eight lines through one point, which is marked. Middle: seven horizontal lines that all cross a "
       "thick vertical line. Right: seven vertical lines that all cross a thick horizontal line. One of the lines is thick in "
       "each panel, the one with the slope 2.")


@figure("g7-blw-charts", size=(FULL, 1.95), panels=3, alt=ALT)
def charts(a, b, c):
    for cv in (a, b, c):
        cv.view(-R, R, -R, R)
    for m in SLOPES + [F(0), None]:
        kw = {"color": "series3", "width": 1.6} if m == 2 else {"color": "series1", "width": style.VECTOR}
        if m is None:
            a.segment((0, -R), (0, R), **kw)
        else:
            k = R / max(1, abs(float(m)))
            a.segment((-k, -k * float(m)), (k, k * float(m)), **kw)
            b.segment((-R, float(m)), (R, float(m)), **kw)
        if m != 0:
            w = 0 if m is None else float(1 / m)
            c.segment((w, -R), (w, R), **kw)
    b.segment((0, -R), (0, R), color="series2", width=2.0)
    c.segment((-R, 0), (R, 0), color="series2", width=2.0)
    a.point((0, 0), color="ink", r=2.2)
    b.label((0, 1.5), "E", pos="right", color="series2", halo=True, gap=4)
    c.label((1.5, 0), "E", pos="above", color="series2", halo=True, gap=4)
    a.caption = "$(x, y)$"
    b.caption = "$(x, y_1), \\ y = xy_1$"
    c.caption = "$(x_1, y), \\ x = x_1y$"
