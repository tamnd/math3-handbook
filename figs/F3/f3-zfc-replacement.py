"""F3, Chapter 1, fig:zfc-replacement. A class function F sends the elements of a set A into the class V, and the
values form the set F[A], which has at most as many elements as A.

The program computes the sample map: four elements, two with one value, so the image has three elements.
"""

from mhb.figlib import FULL, figure, tint

F = {"a_1": "y_1", "a_2": "y_2", "a_3": "y_2", "a_4": "y_3"}
IMAGE = sorted(set(F.values()))
assert len(IMAGE) == 3 <= len(F)

ALT = ("On the left a solid oval A with four dots a1 to a4. On the right a large dashed outline V, the class of all "
       "sets, and inside it a solid oval F of A with three dots y1, y2, y3. Arrows labelled F go from a1 to y1, from "
       "a2 and a3 both to y2, and from a4 to y3.")

YA = {"a_1": 0.9, "a_2": 0.3, "a_3": -0.3, "a_4": -0.9}
YY = {"y_1": 0.75, "y_2": 0.0, "y_3": -0.75}


@figure("f3-zfc-replacement", size=(FULL * 0.9, 2.1), alt=ALT)
def replacement(c):
    c.rounded_rect(-0.6, -1.3, 0.6, 1.3, 0.55, color="ink", width=0.8)
    c.label((0, 1.3), "A", pos="above")
    c.rounded_rect(2.6, -1.7, 7.2, 1.7, 0.4, color="muted", width=0.6, dash="dashed")
    c.label((7.2, 1.7), r"\mathbf{V}", pos="above left", color="muted")
    c.rounded_rect(3.9, -1.15, 5.3, 1.15, 0.6, color="accent", width=0.8, fill=tint("accent", 0.88))
    c.label((4.6, 1.15), "F[A]", pos="above", color="accent")
    for a, y in YA.items():
        c.point((0, y), a, pos="left")
    for v, y in YY.items():
        c.point((4.6, y), v, pos="right", color="accent")
    for a, v in F.items():
        c.arrow((0.12, YA[a]), (4.45, YY[v]), width=0.5)
    c.label((2.2, 1.0), "F", pos="above")
