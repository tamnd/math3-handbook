"""F3, Chapter 9, fig:club-ultrafilter-choice. An ultrafilter takes a set or its complement.

The rectangle S is cut into A and S minus A; the ultrafilter U contains A. A second cut splits A into A_1 and A_2, and U
contains A_1, which is shaded more deeply.
"""

from mhb.figlib import FULL, figure, tint

CUT = [(3.2, 0), (2.9, 1), (3.3, 2), (3.0, 3)]
A = [(0, 0)] + CUT + [(0, 3)]
Y = 1.5
XY = 2.9 + (3.3 - 2.9) * (Y - 1) / (2 - 1)
A1 = [(0, Y), (XY, Y), (3.3, 2), (3.0, 3), (0, 3)]
assert abs(XY - 3.1) < 1e-9

ALT = ("A rectangle S cut by a bent line from top to bottom into a left part A and a right part S minus A. The left "
       "part is shaded and labelled A in U; the right part is labelled S minus A not in U. A horizontal dashed line "
       "cuts A into an upper part A_1, shaded more deeply and labelled in U, and a lower part A_2, labelled not in U.")


@figure("f3-club-ultrafilter-choice", size=(FULL * 0.75, 2.2), alt=ALT)
def ultrafilter_choice(c):
    c.polygon(A, fill=tint("accent", 0.85), color=None)
    c.polygon(A1, fill=tint("accent", 0.6), color=None)
    c.polygon([(0, 0), (6, 0), (6, 3), (0, 3)], color="ink", width=0.7)
    c.polyline(CUT, color="ink", width=0.7)
    c.segment((0, Y), (XY, Y), color="ink", dash="dashed", width=0.5)
    c.label((1.5, 2.25), r"A_1 \in U", pos="center")
    c.label((1.5, 0.75), r"A_2 \notin U", pos="center")
    c.label((4.6, 1.5), r"S \setminus A \notin U", pos="center")
    c.label((6, 3), "S", pos="above right")
    c.brace((0, 3.05), (2.95, 3.05), r"A \in U")
