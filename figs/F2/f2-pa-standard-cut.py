"""F2, Chapter 10, fig:pa-standard-cut. The standard part has no largest element and the nonstandard part has no
least element, so no element sits at the cut between them; a formula that held exactly on the standard part would
give a least nonstandard element.

The program checks that the cut lies strictly between the last drawn standard point and the first drawn
nonstandard point.
"""

from mhb.figlib import FULL, figure

H_IN = 1.15
STD = [0.4 + 0.75 * k for k in range(5)]
NON = [(r"c-3", 8.2), (r"c-2", 9.6), (r"c-1", 11.0), (r"c", 12.4)]
CUT = 6.6
assert STD[-1] < CUT < NON[0][1]

ALT = ("A horizontal line. On the left, standard points 0 to 4 followed by dots and a rightward arrow labelled n "
       "to n plus 1. A dashed vertical line marks the cut. To the right, points c minus 3, c minus 2, c minus 1, c, "
       "preceded by dots, with leftward arrows labelled c to c minus 1. No point sits on the cut.")


@figure("f2-pa-standard-cut", size=(FULL, H_IN), alt=ALT)
def standard_cut(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = 1.1
    c.segment((0.2, y), (W - 0.2, y), color="light", width=0.5)
    for k, x in enumerate(STD):
        c.point((x, y), label=rf"{k}", pos="below", size="footnotesize")
    c.label((4.55, y), r"\cdots", pos="center", size="footnotesize")
    c.arrow((2.5, y + 0.55), (4.6, y + 0.55), color="muted", width=0.5)
    c.label((3.55, y + 0.55), r"n \mapsto n+1", pos="above", size="scriptsize", color="muted")
    c.segment((CUT, 0.25), (CUT, H - 0.1), color="accent", dash="dashed", width=0.6)
    c.label((7.3, y), r"\cdots", pos="center", size="footnotesize")
    for name, x in NON:
        c.point((x, y), label=name, pos="below", size="footnotesize")
    for (_, a), (_, b) in zip(NON[1:], NON):
        c.arrow((a - 0.15, y + 0.4), (b + 0.15, y + 0.4), color="muted", width=0.5)
    c.label((11.0, y + 0.4), r"c \mapsto c-1", pos="above", size="scriptsize", color="muted")
