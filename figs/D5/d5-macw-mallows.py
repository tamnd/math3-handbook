"""D5, Chapter 10, fig:macw-mallows. The bound of Mallows and Sloane and the best known self-dual codes.

The codes are binary and self-dual, with all weights divisible by 4. The largest known minimum distances for the lengths 8 to
72 are from the table in E. M. Rains and N. J. A. Sloane, "Self-Dual Codes" (Table X). For the length 72 a code with d = 12
is known, and the case d = 16 is open.
"""

from mhb.figlib import FULL, figure

BEST = {8: 4, 16: 4, 24: 8, 32: 8, 40: 8, 48: 12, 56: 12, 64: 12, 72: 12}
BOUND = {n: 4 * (n // 24) + 4 for n in BEST}
assert all(BEST[n] == BOUND[n] for n in BEST if n < 72) and BOUND[72] == 16

ALT = ("A step line over the lengths 8 to 72: height 4 up to 16, height 8 from 24 to 40, height 12 from 48 to 64, and height "
       "16 at 72. A filled point stands on the line for each length from 8 to 64. For 72 the filled point is at 12 and a "
       "hollow point with a question mark is at 16.")


@figure("d5-macw-mallows", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def mallows(c):
    c.axes(0, 76, 0, 17, xlabel="n", ylabel="d", xticks=list(range(8, 80, 8)), yticks=[4, 8, 12, 16], over=2)
    for a, b, y in ((8, 24, 4), (24, 48, 8), (48, 72, 12), (72, 76, 16)):
        c.segment((a, y), (b, y), color="series1", width=1.2)
    for x, y in ((24, 4), (48, 8), (72, 12)):
        c.segment((x, y), (x, y + 4), color="series1", width=0.6, dash="dashed")
    for n, d in BEST.items():
        c.point((n, d), color="series2", r=2.3)
    c.point((72, 16), color="series2", r=2.3, hollow=True)
    c.text((71, 16), "open", pos="left", size="footnotesize")
    c.segment((2, 15.5), (6, 15.5), color="series1", width=1.2)
    c.text((7, 15.5), "bound", pos="right", size="footnotesize")
    c.point((4, 13.6), color="series2", r=2.3)
    c.text((7, 13.6), "largest known distance", pos="right", size="footnotesize")
