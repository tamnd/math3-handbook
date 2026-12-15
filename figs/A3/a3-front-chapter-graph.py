"""A3, front matter, fig:a3-chapter-graph. The five parts of A3, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other four parts. An arrow between two upper parts says that a
chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below, and checks that every part uses Part I and that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Groups and their maps", ["1 Symmetries", "2 Subgroups and cosets", "3 Homomorphisms"]),
    "II": ("Part II  Actions", ["4 Group actions", "5 The Sylow theorems", "6 Symmetric groups"]),
    "III": ("Part III  Building groups", ["7 Products", "8 Abelian groups"]),
    "IV": ("Part IV  Structure", ["9 Composition series", "10 Solvable groups"]),
    "V": ("Part V  Presentations", ["11 Free groups", "12 Small groups"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [2, 3], 5: [2, 4], 6: [3, 4], 7: [3, 6], 8: [2, 3], 9: [3, 6], 10: [5, 6, 9],
        11: [2, 3], 12: [5, 7, 8]}
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV", "V"}   # every part uses Part I
ARROWS = [(a, b) for a, b in ALL if a != "I"]
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("II", "V"), ("III", "V")])
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

W, LINE, TOP = 4.9, 0.5, 0.62
X = {"II": 0.0, "III": 5.7, "IV": 11.4, "V": 11.4}
Y0 = {"II": 2.9, "III": 1.55, "IV": 3.55, "V": 1.55}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


BOX = {p: (X[p], Y0[p], X[p] + W, Y0[p] + height(p)) for p in X}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other four parts. Above it, Part II is on the left, Part III in the "
       "middle, and Parts IV and V on the right, Part IV above Part V. Arrows go from Part II to Parts III, IV and V, "
       "and from Part III to Part V.")


def edge(p, side):
    x0, y0, x1, y1 = BOX[p]
    return {"r": (x1, (y0 + y1) / 2), "l": (x0, (y0 + y1) / 2), "t": ((x0 + x1) / 2, y1),
            "b": ((x0 + x1) / 2, y0)}[side]


@figure("a3-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["I"][1]):
        c.text((x0 + 0.2 + 5.4 * i, y0 + 0.3), ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    sides = {("II", "III"): ("r", "l"), ("II", "IV"): ("r", "l"), ("III", "V"): ("r", "l"), ("II", "V"): ("b", "l")}
    for a, b in ARROWS:
        sa, sb = sides[(a, b)]
        p, q = edge(a, sa), edge(b, sb)
        if (a, b) == ("II", "V"):
            # under Part III: down from Part II, along the gap above Part I, up into Part V
            y = 1.35
            c.polyline([(p[0], p[1] - gap), (p[0], y), (q[0] - 0.35, y)], width=0.6)
            c.arrow((q[0] - 0.35, y), (q[0] - gap, q[1] - 0.3), width=0.6)
            continue
        c.arrow((p[0] + gap, p[1]), (q[0] - gap, q[1]), width=0.6)
