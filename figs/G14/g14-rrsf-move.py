"""G14, Chapter 7, fig:rrsf-move. The line L on a cubic surface is replaced by H - L' - L''."""

from mhb.figlib import FULL, figure

CROSSINGS = [(1.1, "H", 1, "series2"), (2.7, "L'", -1, "ink"), (4.3, "L''", -1, "ink")]
assert sum(sign for _, _, sign, _ in CROSSINGS) == -1                # L.H - L.L' - L.L''
S = 6.6

ALT = ("Left: the line L drawn twice, so L meets L in all its points. An arrow leads to the right. Right: L is crossed by "
       "the plane section H, with the number plus 1, and by the lines L' and L'', with the number minus 1 each. "
       "The sum is minus 1.")


@figure("g14-rrsf-move", size=(FULL, 1.9), alt=ALT)
def move(c):
    c.segment((0, 0.05), (4.0, 0.05), color="series1", width=1.4)
    c.segment((0, -0.05), (4.0, -0.05), color="series2", width=1.4)
    c.label((-0.1, 0), "L", pos="left", size="small", color="series1")
    c.label((2.0, 0.15), r"L \cdot L", pos="above", size="small")
    c.arrow((4.5, 0), (5.7, 0), width=0.9)
    c.segment((S, 0), (S + 5.4, 0), color="series1", width=1.4)
    c.label((S + 5.5, 0), "L", pos="right", size="small", color="series1")
    for x, name, sign, col in CROSSINGS:
        c.segment((S + x - 0.35, -1.1), (S + x + 0.35, 1.1), color=col, width=1.4,
                  dash="dashed" if name == "H" else "solid")
        c.point((S + x, 0), color=col, r=2.6)
        c.label((S + x + 0.38, 1.15), name, pos="above", size="small", color=col)
        c.label((S + x + 0.12, -0.08), "+1" if sign > 0 else "-1", pos="below right", size="small", color=col)
    c.label((S + 2.7, -1.45), r"L \cdot (H - L' - L'') = 1 - 1 - 1 = -1", pos="below", size="small")
