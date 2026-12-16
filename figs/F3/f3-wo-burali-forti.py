"""F3, Chapter 3, fig:wo-burali-forti. The ordinals have no top.

The class Ord is drawn as an increasing line of points with an arrow that goes on. A set S of ordinals is marked with
a bracket; its union, sup S, is an ordinal at or after all of them, and sup S + 1 comes after that. If Ord were a set,
it would be such an S, and sup Ord + 1 would be an ordinal after every ordinal. The program checks the order of the
marked positions.
"""

from mhb.figlib import FULL, figure

R = 0.7
POS = {"0": 0.0, "\\omega": 2.2, "\\omega \\cdot 2": 3.6, "\\omega^2": 5.0}
S = [1.0, 2.6, 3.2, 4.1, 5.3, 5.8, 6.15, 6.35]
SUP, SUP1 = 6.6, 7.0
assert all(x < SUP for x in S) and SUP < SUP1 < 9.5

ALT = ("A long horizontal arrow marked Ord, the class of all ordinals, with points 0, omega, omega times 2 and omega "
       "squared along it. A set S of ordinals is shown as dots in colour that crowd toward a point marked sup S. Just "
       "after it is a point marked sup S plus 1. The arrow goes on to the right beyond every mark.")


@figure("f3-wo-burali-forti", size=(FULL, 0.95), alt=ALT)
def burali_forti(c):
    c.arrow((0, 0), (9.8, 0), color="muted")
    c.label((9.8, 0), r"\mathbf{Ord}", pos="right")
    for t, x in POS.items():
        c.point((x, 0), r=1.4)
        c.label((x, 0), t, pos="below", size="small")
    for x in S:
        c.point((x, 0), r=1.5, color="accent")
    c.point((SUP, 0), r=2.2, hollow=True, color="accent")
    c.label((SUP, 0), r"\sup S", pos="above", color="accent", size="small")
    c.point((SUP1, 0), r=1.5)
    c.label((SUP1 + 0.15, 0), r"\sup S + 1", pos="above right", size="small")
