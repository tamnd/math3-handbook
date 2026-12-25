"""D14, Chapter 2, fig:npcr-dovetail. The steps that four programs get in each stage of the universal search."""

import math

from mhb.figlib import FULL, figure

NEED = 20                                 # the steps that A_4 needs
CODES = (1, 2, 3, 4)


def share(i, j):
    """The steps of the program with a code of i letters in stage j."""
    return 2 ** (j - 2 * i) if j >= 2 * i else 0


LAST = next(j for j in range(2, 99) if share(4, j) >= NEED)
assert LAST == 13 and share(4, LAST) == 32
TOTALS = [sum(share(i, j) for j in range(2, LAST + 1)) for i in (1, 2, 3)] + [
    sum(share(4, j) for j in range(2, LAST)) + NEED]
assert TOTALS == [4095, 1023, 255, 31 + 20] and sum(TOTALS) == 5424 and NEED * 4**4 == 5120
assert next(j for j in range(2, 99) if share(3, j) >= 1000) == 16

ALT = ("Four rising lines of dots over the stages 2 to 13, with the steps on a logarithmic axis from 1 to 2048. The line "
       "of A1 starts at stage 2 and ends at 2048. The lines of A2, A3 and A4 start at the stages 4, 6 and 8 and end at "
       "512, 128 and 32. All four have the same slope. A dashed horizontal line is at 20 steps, and only the last dot "
       "of A4, at stage 13, is above it on its line. This dot has a ring.")

STYLES = {1: ("muted", "solid"), 2: ("muted", "dashed"), 3: ("ink", "dotted"), 4: ("accent", "solid")}


@figure("d14-npcr-dovetail", size=(FULL, 2.7), aspect="auto", alt=ALT)
def dovetail(c):
    ticks = [0, 2, 4, 6, 8, 10]
    c.axes(1.5, 13, 0, 11, xlabel="", ylabel="", xticks=range(2, 14), yticks=ticks,
           yticklabels=[str(2**t) for t in ticks], origin=(1.5, 0), zero="", over=0.4)
    c.text((7.25, -1.75), "stage", size="footnotesize")
    c.text((1.5, 11.6), "steps", pos="above", size="footnotesize")
    c.segment((1.5, math.log2(NEED)), (13.3, math.log2(NEED)), color="ink", width=0.7, dash="dashed")
    c.label((1.9, math.log2(NEED)), "20", pos="above", size="footnotesize")
    for i in CODES:
        color, dash = STYLES[i]
        pts = [(j, math.log2(share(i, j))) for j in range(2 * i, LAST + 1)]
        c.path(pts, color=color, width=1.2, dash=dash)
        c.points(pts, color=color, r=1.6)
        c.label((13.15, pts[-1][1]), f"A_{i}", pos="right", color=color, gap=5)
    c.point((LAST, math.log2(share(4, LAST))), color="accent", hollow=True, r=4.0)
