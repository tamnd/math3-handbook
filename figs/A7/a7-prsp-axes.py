"""A7, Chapter 1, fig:prsp-axes. Spec k[x, y]/(xy), drawn by its real points, with its two components.

The components are the y-axis V(x) and the x-axis V(y), each with its generic point drawn as a light band along it.
They meet in the closed point (x, y). The program checks that xy vanishes on both axes, that the axes meet only at
the origin, and that neither axis lies in the other, so both are components.
"""

from mhb.figlib import WIDE, figure, tint

R = 1.5
XAXIS = [(round(-R + 0.1 * k, 6), 0.0) for k in range(31)]
YAXIS = [(0.0, round(-R + 0.1 * k, 6)) for k in range(31)]
assert all(x * y == 0 for x, y in XAXIS + YAXIS)
assert set(XAXIS) & set(YAXIS) == {(0.0, 0.0)}
assert any(x != 0 for x, _ in XAXIS) and any(y != 0 for _, y in YAXIS)

ALT = ("Two crossing lines, the horizontal and the vertical axis, each inside a light band. The vertical line is "
       "labeled V(x bar) at its top, with its band labeled (x bar); the horizontal line is labeled V(y bar) at its right "
       "end, with its band labeled (y bar). A dot at the crossing is labeled (x bar, y bar).")

COL = "accent"


@figure("a7-prsp-axes", size=(WIDE * 0.6, 2.0), alt=ALT)
def axes(c):
    for line in (XAXIS, YAXIS):
        c.path([line[0], line[-1]], color=tint(COL, 0.8), width=9, layer=1)
        c.curve([line[0], line[-1]], color=COL)
    c.label((0, R), r"V(\bar{x})", pos="above", size="footnotesize")
    c.label((R, 0), r"V(\bar{y})", pos="right", size="footnotesize")
    c.label((0.12, 0.9), r"(\bar{x})", pos="right", size="footnotesize")
    c.label((-0.9, 0.12), r"(\bar{y})", pos="above", size="footnotesize")
    c.point((0, 0), color=COL)
    c.label((0.08, -0.08), r"(\bar{x}, \bar{y})", pos="below right", size="footnotesize")
