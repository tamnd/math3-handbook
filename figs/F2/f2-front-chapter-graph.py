"""F2, front matter, fig:f2-chapter-graph. The four parts of F2, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other three parts. An arrow between two upper parts says that a
chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below, and checks that every part uses Part I and that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Propositional logic", ["1 Formulas", "2 Boolean algebras", "3 Natural deduction",
                                          "4 Soundness, completeness"]),
    "II": ("Part II  First-order logic", ["5 Languages, structures", "6 First-order deduction"]),
    "III": ("Part III  Completeness", ["7 Henkin's method", "8 Compactness"]),
    "IV": ("Part IV  Theories, arithmetic", ["9 Definable sets", "10 Peano arithmetic", "11 Incompleteness"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1], 4: [1, 3], 5: [1], 6: [3, 5], 7: [4, 5, 6], 8: [2, 7], 9: [5, 8], 10: [8, 9],
        11: [1, 5, 7, 10]}
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV"}   # every part uses Part I
ARROWS = [(a, b) for a, b in ALL if a != "I"]
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("III", "IV")])
ORDER = ["I", "II", "III", "IV"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

LINE, TOP = 0.5, 0.62
X = {"II": (0.0, 4.7), "III": (5.5, 9.9), "IV": (10.7, 16.3)}
Y0 = 1.55
H = TOP + LINE * max(len(chs) for _, chs in PARTS.values() if len(chs) < 4) + 0.2   # the upper boxes have one height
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


@figure("f2-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for x, ch in zip([0.2, 3.1, 7.1, 11.25], PARTS["I"][1]):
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
