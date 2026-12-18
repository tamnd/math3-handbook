"""A6, front matter, fig:a6-chapter-graph. The five parts of A6, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other four parts. An arrow between two upper parts says that
a chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below: it draws the arrows that no path of other arrows already gives, checks that every part uses
Part I, and checks that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Modules and exact sequences",
          ["1 Modules over a ring", "2 Exact sequences", "3 Projective modules", "4 Modules over a PID"]),
    "II": ("Part II  Tensor and Hom",
           ["5 Tensor products", "6 Hom and adjunction", "7 Injective and flat modules", "8 Tensor algebras"]),
    "III": ("Part III  Chain conditions", ["9 Length and Krull-Schmidt"]),
    "IV": ("Part IV  Semisimple rings",
           ["10 Semisimple modules", "11 Artin-Wedderburn", "12 The Jacobson radical"]),
    "V": ("Part V  Algebras and equivalence", ["13 Central simple algebras", "14 Morita equivalence"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [1, 3], 5: [1, 2], 6: [1, 2, 3, 5], 7: [2, 3, 5, 6], 8: [5], 9: [1, 2],
        10: [1, 9], 11: [1, 10], 12: [3, 9, 11], 13: [5, 11], 14: [3, 6, 11]}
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
assert sorted(ARROWS) == sorted([("II", "V"), ("III", "IV"), ("IV", "V")])
assert all(reaches(ARROWS, a, b) for a, b in UPPER)   # every use is shown by a path of arrows
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

W, LINE, TOP = 7.5, 0.5, 0.62


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


# Middle row: Part II on the left, Part III on the right, with their tops in line. Top row: Part V above Part II, Part IV above Part III.
X = {"II": 0.0, "III": 8.8, "V": 0.0, "IV": 8.8}
Y = {"II": 1.55}
Y["III"] = Y["II"] + height("II") - height("III")   # the tops of Part II and Part III line up
Y["V"] = Y["IV"] = Y["II"] + height("II") + 0.6
BOX = {p: (X[p], Y[p], X[p] + W, Y[p] + height(p)) for p in X}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)
assert BOX["II"][3] < BOX["V"][1] and BOX["III"][3] < BOX["IV"][1]   # the rows do not overlap

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other four parts. Above it, Part II is on the left and Part III on "
       "the right. In the top row, Part V is on the left, above Part II, and Part IV is on the right, above "
       "Part III. Arrows go up from Part II to Part V and from Part III to Part IV, and an arrow goes left from "
       "Part IV to Part V.")


@figure("a6-front-chapter-graph", size=(FULL, 3.2), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["I"][1]):
        c.text((x0 + 0.2 + 4.0 * i, y0 + 0.3), r"\strut " + ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), r"\strut " + ch, pos="right")
    gap = 0.08
    # Part II to Part V, straight up
    xv = BOX["II"][0] + 5.5
    c.arrow((xv, BOX["II"][3] + gap), (xv, BOX["V"][1] - gap), width=0.6)
    # Part III to Part IV, straight up
    xi = BOX["III"][0] + 5.5
    c.arrow((xi, BOX["III"][3] + gap), (xi, BOX["IV"][1] - gap), width=0.6)
    # Part IV to Part V, across the top row
    y = BOX["V"][1] + 0.5
    c.arrow((BOX["IV"][0] - gap, y), (BOX["V"][2] + gap, y), width=0.6)
