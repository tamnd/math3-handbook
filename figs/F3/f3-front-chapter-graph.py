"""F3, front matter, fig:f3-chapter-graph. The four parts of F3, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other three parts. An arrow between two upper parts says that a
chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below, and checks that every part uses Part I and that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Axioms", ["1 Paradoxes, axioms", "2 Relations, naturals"]),
    "II": ("Part II  Ordinals", ["3 Well-orders, ordinals", "4 Transfinite recursion", "5 Ordinal arithmetic"]),
    "III": ("Part III  Cardinals, choice", ["6 Cardinals", "7 Choice, Zorn", "8 Cofinality, König"]),
    "IV": ("Part IV  Beyond cardinals", ["9 Filters, clubs", "10 Cumulative hierarchy", "11 Sets in Lean"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [2], 4: [3], 5: [4], 6: [3, 4, 5], 7: [1, 4, 6], 8: [6, 7], 9: [7, 8], 10: [1, 4, 8],
        11: [1, 3, 6, 8]}
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV"}   # every part uses Part I
ARROWS = [(a, b) for a, b in ALL if a != "I"]
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("III", "IV")])
ORDER = ["I", "II", "III", "IV"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

LINE, TOP = 0.5, 0.62
X = {"II": (0.0, 4.5), "III": (5.3, 10.4), "IV": (11.2, 16.3)}
Y0 = 1.55
H = TOP + LINE * max(len(PARTS[p][1]) for p in X) + 0.2   # the upper boxes have one height
BOX = {p: (x0, Y0, x1, Y0 + H) for p, (x0, x1) in X.items()}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other three parts. Above it, Part II is on the left, Part III in the "
       "middle and Part IV on the right. Arrows go from Part II to Part III and from Part III to Part IV, and a third "
       "arrow goes over Part III from Part II to Part IV.")


def edge(p, side):
    x0, y0, x1, y1 = BOX[p]
    return {"r": (x1, (y0 + y1) / 2), "l": (x0, (y0 + y1) / 2), "t": ((x0 + x1) / 2, y1),
            "b": ((x0 + x1) / 2, y0)}[side]


@figure("f3-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for x, ch in zip([0.2, 5.5], PARTS["I"][1]):
        c.text((x0 + x, y0 + 0.3), ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    for a, b in ARROWS:
        if (a, b) == ("II", "IV"):
            # over Part III: up from Part II, along the space above Part III, down into Part IV
            p, q = edge(a, "t"), edge(b, "t")
            y = BOX["IV"][3] + 0.35
            c.polyline([(p[0], p[1] + gap), (p[0], y), (q[0], y)], width=0.6)
            c.arrow((q[0], y), (q[0], q[1] + gap), width=0.6)
            continue
        p, q = edge(a, "r"), edge(b, "l")
        c.arrow((p[0] + gap, p[1]), (q[0] - gap, q[1]), width=0.6)
