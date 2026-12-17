"""A5, front matter, fig:a5-chapter-graph. The five parts of A5, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other four parts. An arrow between two upper parts says that
a chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below: it draws the arrows that no path of other arrows already gives, checks that every part uses
Part I, and checks that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Fields and extensions", ["1 Field extensions", "2 Splitting fields", "3 Ruler and compass"]),
    "II": ("Part II  Separable, normal and finite", ["4 Separability and normality", "5 Finite fields"]),
    "III": ("Part III  The Galois correspondence", ["6 The fundamental theorem", "7 Cyclotomic extensions"]),
    "IV": ("Part IV  Equations", ["8 Radicals", "9 The quintic", "10 Computing Galois groups"]),
    "V": ("Part V  Beyond finite extensions", ["11 Algebraic closure", "12 Infinite Galois theory"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [1, 2], 5: [2, 4], 6: [2, 4], 7: [5, 6], 8: [6, 7], 9: [2, 8], 10: [5, 6, 9],
        11: [1, 2], 12: [5, 6, 11]}
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV", "V"}   # every part uses Part I
UPPER = [(a, b) for a, b in ALL if a != "I"]


def reaches(edges, a, b):
    """Whether a path of the given edges leads from a to b."""
    seen, todo = set(), [a]
    while todo:
        x = todo.pop()
        for u, v in edges:
            if u == x and v not in seen:
                seen.add(v)
                todo.append(v)
    return b in seen


# Draw an arrow only when no path through the other arrows gives it.
ARROWS = [e for e in UPPER if not reaches([f for f in UPPER if f != e], *e)]
assert sorted(ARROWS) == sorted([("II", "III"), ("III", "IV"), ("III", "V")])
assert all(reaches(ARROWS, a, b) for a, b in UPPER)   # every use is shown by a path of arrows
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

W, LINE, TOP = 7.5, 0.5, 0.62
X = {"II": 0.0, "III": 8.8, "IV": 0.0, "V": 8.8}
Y = {"II": 1.55, "III": 1.55, "IV": 4.25, "V": 4.25}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


BOX = {p: (X[p], Y[p], X[p] + W, Y[p] + height(p)) for p in X}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)
assert BOX["II"][3] < BOX["IV"][1] and BOX["III"][3] < BOX["V"][1]   # the rows do not overlap

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other four parts. Above it, Part II is on the left and Part III on "
       "the right, with an arrow from Part II to Part III. In the top row, Part IV is on the left and Part V on the "
       "right. Arrows go up from Part III to Part V, and diagonally from Part III to Part IV.")


@figure("a5-front-chapter-graph", size=(FULL, 2.9), alt=ALT)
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
    # Part II to Part III, across the middle row
    y = Y["II"] + 0.5
    c.arrow((BOX["II"][2] + gap, y), (BOX["III"][0] - gap, y), width=0.6)
    # Part III to Part V, straight up
    xv = BOX["III"][0] + 5.5
    c.arrow((xv, BOX["III"][3] + gap), (xv, BOX["V"][1] - gap), width=0.6)
    # Part III to Part IV, up and to the left
    c.arrow((BOX["III"][0] + 1.5, BOX["III"][3] + gap), (BOX["IV"][2] - 1.5, BOX["IV"][1] - gap), width=0.6)
