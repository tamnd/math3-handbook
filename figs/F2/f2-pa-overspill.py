"""F2, Chapter 10, fig:pa-overspill. Overspill: if a formula holds at every standard number, it holds on an
interval that runs past the standard part up to some nonstandard c.

The program checks that the accent interval starts at 0 and ends at a point to the right of the cut.
"""

from mhb.figlib import FULL, figure

H_IN = 1.15
STD = [0.4 + 0.75 * k for k in range(6)]
CUT = 6.0
C_AT = 9.6
assert STD[0] < STD[-1] < CUT < C_AT

ALT = ("A horizontal line. Filled points 0 to 5 on the left, followed by dots and a dashed vertical line for the "
       "end of the standard part. A thick accent bar runs from 0 past the dashed line to a nonstandard point c. "
       "Above the bar: phi holds. Further right the line continues with dots.")


@figure("f2-pa-overspill", size=(FULL, H_IN), alt=ALT)
def overspill(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = 1.0
    c.segment((0.2, y), (W - 0.2, y), color="light", width=0.5)
    c.segment((STD[0], y), (C_AT, y), color="accent", width=2.4)
    for k, x in enumerate(STD):
        c.point((x, y), label=rf"{k}", pos="below", size="footnotesize")
    c.label((5.3, y - 0.35), r"\cdots", pos="center", size="footnotesize")
    c.segment((CUT, 0.2), (CUT, H - 0.15), color="muted", dash="dashed", width=0.6)
    c.text((CUT - 0.1, H - 0.15), "standard part", pos="below left", size="scriptsize", color="muted")
    c.point((C_AT, y), label=r"c", pos="below", color="accent", size="footnotesize")
    c.label((2.9, y + 0.15), r"\varphi(x) \text{ holds for all } x \le c", pos="above",
            size="footnotesize", color="accent")
    c.label((11.6, y), r"\cdots", pos="center", size="footnotesize")
