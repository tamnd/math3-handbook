"""F9, Chapter 3, fig:gchl-seal. The limit step alpha: each chosen branch contains an element of the guessed antichain."""

from mhb.figlib import FULL, figure, tint

TOP, LATER = 2.7, 3.35
ROOT = (4.5, 0.0)
# Three branches through the tree below alpha. RING is the place of the ring on the branch, NODE the place of x.
BRANCHES = [
    {"pts": [ROOT, (2.9, 0.6), (2.1, 1.2), (1.8, 1.75), (1.5, 2.25), (1.4, TOP)], "ring": 3, "node": 1, "name": "x"},
    {"pts": [ROOT, (4.4, 0.6), (4.7, 1.1), (4.3, 1.6), (4.6, 2.2), (4.5, TOP)], "ring": 2, "node": 3, "name": "x'"},
    {"pts": [ROOT, (6.2, 0.6), (7.0, 1.2), (7.3, 1.7), (7.7, 2.2), (7.7, TOP)], "ring": 1, "node": 1, "name": "x''"},
]
for b in BRANCHES:
    assert all(p[1] < q[1] for p, q in zip(b["pts"], b["pts"][1:])) and b["pts"][-1][1] == TOP
    assert 0 < b["ring"] < len(b["pts"]) - 1            # each branch contains a ring below the level alpha
assert [b["ring"] > b["node"] for b in BRANCHES] == [True, False, False]

ALT = ("A tree below a horizontal line with the label T_alpha. Three thick paths go from the root up to this line, and each "
       "of them passes one node with a ring. The rings are at different heights. A node x is below its ring, a node x' "
       "is above its ring, and a node x'' is a ring. At the top of each path there is a new node on the line, and "
       "short lines lead from it to later nodes.")


@figure("f9-gchl-seal", size=(FULL * 0.95, 2.2), alt=ALT)
def seal(c):
    shade = [(4.0, -0.15), (5.0, -0.15), (6.8, 0.4), (7.7, 1.15), (8.4, 2.0), (8.7, TOP), (0.4, TOP), (0.7, 2.0),
             (1.3, 1.15), (2.2, 0.4)]
    c.polygon(shade, fill=tint("accent", 0.9), color=None, width=0)
    c.segment((0.2, TOP), (8.9, TOP), color="muted", width=0.7)
    c.label((8.9, TOP), r"T_\alpha", pos="right", size="footnotesize", gap=4)
    c.text((9.05, 1.2), "the tree so far", pos="center", size="footnotesize")
    for p, q in (((2.9, 0.6), (3.2, 1.2)), ((2.1, 1.2), (2.7, 1.8)), ((4.7, 1.1), (5.4, 1.6)), ((4.4, 0.6), (3.8, 1.2)),
                 ((7.0, 1.2), (6.4, 1.75)), ((6.2, 0.6), (5.9, 1.2))):
        c.segment(p, q, color="muted", width=0.6)
        c.point(q, r=1.3, color="muted")
    for b in BRANCHES:
        pts = b["pts"]
        c.polyline(pts, color="accent", width=1.6)
        for p in pts[1:-1]:
            c.point(p, r=1.5)
        c.point(pts[b["ring"]], r=4.4, color="ink", hollow=True)
        x, y = pts[-1]
        for dx in (-0.3, 0.3):
            c.segment((x, y), (x + dx, LATER), color="muted", width=0.6, dash="dashed")
            c.point((x + dx, LATER), r=1.4, color="muted")
        c.point((x, y), r=2.6, color="accent")
        c.label(pts[b["node"]], b["name"], pos="left" if b["node"] == 1 and b["ring"] == 3 else "right",
                size="footnotesize", gap=7)
    c.point(ROOT, r=1.8)
    c.label(BRANCHES[0]["pts"][3], r"A_\alpha", pos="left", size="footnotesize", gap=7)
