"""D7, Chapter 12, fig:hcon-sum-free. The 16 sum-free subsets of {1, ..., 5} under two containers. Checked: the list of the sets,
the numbers 5 and 11, that each set lies in its container, and that both containers have a sum of two members."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations  # noqa: E402

ALL = [set(s) for k in range(6) for s in combinations(range(1, 6), k)]
FREE = [s for s in ALL if not any(x + y in s for x in s for y in s)]
YES = [s for s in FREE if 1 in s]
NO = [s for s in FREE if 1 not in s]
assert len(FREE) == 16 and len(YES) == 5 and len(NO) == 11
BOX = [{1, 3, 4, 5}, {2, 3, 4, 5}]
assert all(s <= BOX[0] for s in YES) and all(s <= BOX[1] for s in NO)
assert BOX[0] not in FREE and BOX[1] not in FREE

ALT = ("The question whether 1 is a member stands above two strips of five cells, joined to it by an arrow with yes and an arrow with "
       "no. The left strip has the numbers 1, 3, 4 and 5, and the right strip 2, 3, 4 and 5; the other cell has a cross. Below the left "
       "strip are 5 strips with shaded cells for the members of the sets, and below the right strip are 11.")


def strip(c, x, y, s, w, box):
    """The members of s as shaded cells; the center of the strip is (x, y) and a cell has the width w."""
    for v in range(1, 6):
        a, b = x + (v - 3.5) * w, x + (v - 2.5) * w
        pts = [(a, y - w / 2), (b, y - w / 2), (b, y + w / 2), (a, y + w / 2)]
        if v in s:
            c.region(pts, color="grey" if box else "accent", k=0.8 if box else 0.6)
        c.polygon(pts, color="ink" if box else "muted", width=style.VECTOR if box else style.CONSTR)
        if v in s:
            c.label(((a + b) / 2, y), str(v), pos="center", size="footnotesize" if box else "scriptsize")
        elif box:
            for t in (1, -1):
                c.polyline([(a + 0.25 * w, y - 0.25 * w * t), (b - 0.25 * w, y + 0.25 * w * t)], color="muted", width=style.VECTOR)


@figure("d7-hcon-sum-free", size=(FULL, 2.7), aspect="equal", alt=ALT)
def draw(c):
    left, right, w = 0.9, 8.1, 0.3
    top = (4.0, 4.4)
    c.label(top, r"1 \in I\,?", pos="center", size="footnotesize")
    c.arrow((top[0] - 0.7, 4.3), (left + 0.6, 3.6), color="muted")
    c.arrow((top[0] + 0.7, 4.3), (right - 0.8, 3.6), color="muted")
    c.text((2.05, 4.1), "yes", size="footnotesize")
    c.text((6.4, 4.12), "no", size="footnotesize")
    strip(c, left, 3.25, BOX[0], 0.44, True)
    strip(c, right, 3.25, BOX[1], 0.44, True)
    for i, s in enumerate(YES):
        strip(c, left + (i % 2 - 0.5) * 1.8, 2.35 - 0.6 * (i // 2), s, w, False)
    for i, s in enumerate(NO):
        strip(c, right + (i % 3 - 1) * 1.8, 2.35 - 0.6 * (i // 3), s, w, False)
