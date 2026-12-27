"""F8, Chapter 12, fig:stbl-heir. The type of an element above all rational numbers, with its heir and its coheir.

The program puts Q below 0 and b at the ordinal-like place (1, 0) of pairs (level, number) with the dictionary order. It
checks the order of the points: Q < coheir < b < heir.
"""

from mhb.figlib import FULL, figure, tint

LEVEL = {"q": [(0, k) for k in range(-3, 4)], "coheir": (1, -1), "b": (1, 0), "heir": (1, 1)}
assert all(q < LEVEL["coheir"] for q in LEVEL["q"])
assert LEVEL["coheir"] < LEVEL["b"] < LEVEL["heir"]

ALT = ("A horizontal line. On its left part lie the rational numbers. Far to the right is a point b. The coheir puts x "
       "between the rational numbers and b, and the heir puts x to the right of b.")


@figure("f8-stbl-heir", size=(FULL * 0.8, 1.05), alt=ALT)
def heir(c):
    X = {"coheir": 6.1, "b": 7.5, "heir": 8.9}
    assert X["coheir"] < X["b"] < X["heir"]
    c.polygon([(0, 0.13), (4.7, 0.13), (4.7, -0.13), (0, -0.13)], fill=tint("accent", 0.7), color="light", width=0.3)
    c.segment((-0.2, 0), (4.7, 0), color="ink", width=0.9)
    c.segment((4.7, 0), (10.1, 0), color="muted", width=0.7, dash="dashed")
    c.label((2.35, 0.5), r"\mathbb{Q}", pos="center", size="small")
    c.point((X["b"], 0), r=2.4)
    c.label((X["b"], 0.45), "b", pos="center", size="small")
    for k in ("coheir", "heir"):
        c.point((X[k], 0), r=2.6, color="accent", hollow=True)
        c.label((X[k], 0.45), "x", pos="center", size="small", color="accent")
        c.text((X[k], -0.5), k, size="footnotesize", color="accent")
