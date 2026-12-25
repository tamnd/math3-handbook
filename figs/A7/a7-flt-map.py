"""A7, Chapter 12, fig:flt-map. The implications between the notions of the chapter.

Upper row: projective, locally free and flat agree for finitely presented modules. Lower row: faithfully flat gives
flat, flat gives going down, and going down gives the dimension formula for Noetherian local rings. A flat local
homomorphism is faithfully flat. The program checks that the upper arrows form one cycle of equivalences, that the
lower row has no cycle, and that every notion of the lower row is reached from the flat local homomorphisms.
"""

from mhb.figlib import WIDE, figure, tint

UPPER = [("proj", "free"), ("free", "proj"), ("free", "flat"), ("flat", "free")]
LOWER = [("loc", "ff"), ("ff", "fl"), ("fl", "gd"), ("gd", "dim")]


def reached(start, edges):
    seen, todo = {start}, [start]
    while todo:
        n = todo.pop()
        for a, b in edges:
            if a == n and b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


for n in ("proj", "free", "flat"):
    assert reached(n, UPPER) == {"proj", "free", "flat"}
assert reached("loc", LOWER) == {"loc", "ff", "fl", "gd", "dim"}
assert all(a not in reached(b, LOWER) for a, b in LOWER)

ALT = ("Eight rounded boxes. Upper row, with the heading finitely presented modules: projective, locally free and flat, "
       "joined by double arrows. Below, with the heading ring maps: faithfully flat, flat, going down and the dimension "
       "formula, joined by single arrows from left to right. Under faithfully flat the box flat local map has an arrow "
       "up to it.")

COL = "accent"
H = 0.44
BOX = {"proj": (2.7, 2.75, 1.5, "projective"), "free": (5.0, 2.75, 2.1, "locally free"), "flat": (7.1, 2.75, 1.0, "flat"),
       "ff": (1.25, 1.2, 2.25, "faithfully flat"), "fl": (3.5, 1.2, 1.0, "flat"), "gd": (5.6, 1.2, 1.6, "going down"),
       "dim": (8.5, 1.2, 2.3, "dimension formula"), "loc": (1.25, 0.0, 2.25, "flat local map")}


@figure("a7-flt-map", size=(WIDE, 2.3), alt=ALT)
def chapter_map(c):
    for x, y, w, words in BOX.values():
        c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.1, color=tint(COL, 0.35), width=0.7)
        c.text((x, y), words, pos="center", size="footnotesize")

    def side(key, s):
        x, y, w = BOX[key][:3]
        return (x + s * (w / 2 + 0.06), y)

    for a, b in (("proj", "free"), ("free", "flat")):
        assert (a, b) in UPPER and (b, a) in UPPER
        c.arrow(side(a, 1), side(b, -1), color=COL, width=0.7, both=True)
    for a, b in LOWER[1:]:
        c.arrow(side(a, 1), side(b, -1), color=COL, width=0.7)
    x, y = BOX["loc"][:2]
    c.arrow((x, y + H / 2 + 0.05), (x, BOX["ff"][1] - H / 2 - 0.05), color=COL, width=0.7)
    c.text((4.9, 3.2), "finitely presented modules", pos="center", size="footnotesize", color="muted")
    c.text((4.55, 1.65), "ring maps", pos="center", size="footnotesize", color="muted")
    c.text((7.0, 0.75), "Noetherian local rings", pos="center", size="footnotesize", color="muted")
