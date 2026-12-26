"""F14, Chapter 8, fig:cody-gluing. The orbits of a small group action on a product of two sets.

The group with two elements acts on X = {1, 2, 3} from the right and on Y = {a, b} from the left. The program computes
the pairs that the rule (xg, y) ~ (x, gy) identifies.
"""

from mhb.figlib import FULL, figure

X, Y = "123", "ab"
XG = {"1": "2", "2": "1", "3": "3"}
GY = {"a": "b", "b": "a"}
JOIN = {frozenset({(XG[x], y), (x, GY[y])}) for x in X for y in Y}
CLASSES = sorted(sorted(j) for j in JOIN)
assert CLASSES == [[("1", "a"), ("2", "b")], [("1", "b"), ("2", "a")], [("3", "a"), ("3", "b")]]

ALT = ("Six pairs in two rows. The upper row has the pairs (1, a), (2, a), (3, a), and the lower row has the pairs "
       "(1, b), (2, b), (3, b). Line 1 joins (1, a) and (2, b). Line 2 joins (1, b) and (2, a), and the two lines "
       "cross. Line 3 is vertical and joins (3, a) and (3, b).")
PLACE = {"1": 0.0, "2": 2.6, "3": 4.8}
COLOR = ["accent", "ink", "muted"]


@figure("f14-cody-gluing", size=(FULL, 1.7), alt=ALT)
def gluing(c):
    at = {(x, y): (PLACE[x], 1.3 if y == "a" else 0.0) for x in X for y in Y}
    for k, (p, q) in enumerate(CLASSES):
        (x0, y0), (x1, y1) = at[p], at[q]
        c.segment((x0, y0), (x1, y1), color=COLOR[k], width=1.3)
        t = 0.24
        c.label((x0 + t * (x1 - x0), y0 + t * (y1 - y0)), str(k + 1), pos="right" if k == 2 else 90 if k == 0 else -90,
                color=COLOR[k], size="footnotesize")
    for (x, y), p in at.items():
        c.point(p, r=2.2)
        c.label(p, f"({x}, {y})", pos="above" if y == "a" else "below", size="small")
