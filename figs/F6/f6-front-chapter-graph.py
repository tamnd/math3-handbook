"""F6, front matter, fig:f6-chapter-graph. The five parts of F6, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other four parts. An arrow between two upper parts says that
a chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below: it draws the arrows that no path of other arrows already gives, checks that every part uses
Part I, checks that the arrows form no cycle, and checks the reading paths of the front matter against the list.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Categories, functors and representability",
          ["1 Categories", "2 Functors", "3 Equivalences", "4 The Yoneda lemma"]),
    "II": ("Part II  Limits and adjoints", ["5 Limits and colimits", "6 Adjunctions", "7 Adjoint functor theorems"]),
    "III": ("Part III  Monads, abelian, monoidal", ["8 Monads", "9 Abelian categories", "10 Monoidal and closed"]),
    "IV": ("Part IV  Kan extensions and sheaves", ["11 Kan extensions", "12 Sheaves"]),
    "V": ("Part V  Category theory in Lean", ["13 Category theory in Mathlib"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [1, 2], 5: [1, 2, 4], 6: [2, 4, 5], 7: [5, 6], 8: [2, 6], 9: [2, 5, 6], 10: [2, 5, 6],
        11: [4, 5, 6], 12: [2, 4, 5, 6], 13: [1, 2, 4, 5, 6]}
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
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("II", "V")])
assert all(reaches(ARROWS, a, b) for a, b in UPPER)   # every use is shown by a path of arrows
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward


def closed(chapters):
    """Whether a set of chapters contains every chapter that one of its chapters uses."""
    return all(set(USES.get(c, [])) <= set(chapters) for c in chapters)


# The reading paths of the front matter: each one must contain the chapters that its chapters use.
CORE = [1, 2, 4, 5, 6]
PATHS = {"core": CORE, "A10": CORE + [3, 9, 11, 12], "G13": CORE + [10, 12], "F10": CORE + [7, 8, 10, 12],
         "F14": CORE + [8, 10, 11], "formal": [1, 2, 4, 5, 6, 13], "semester": [1, 2, 3, 4, 5, 6, 7, 9]}
assert all(closed(p) for p in PATHS.values())

W, LINE, TOP = 7.5, 0.5, 0.62
X = {"II": 0.0, "V": 8.8, "III": 0.0, "IV": 8.8}
Y = {"II": 1.55, "V": 1.55, "III": 4.8, "IV": 4.8}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


BOX = {p: (X[p], Y[p], X[p] + W, Y[p] + height(p)) for p in X}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)
assert BOX["II"][3] < BOX["III"][1] and BOX["V"][3] < BOX["IV"][1]   # the rows do not overlap

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and short titles of its chapters. Part I is "
       "a wide band along the bottom, under the other four parts. Above it, Part II is on the left and Part V on the "
       "right, with an arrow from Part II to Part V. In the top row, Part III is on the left and Part IV on the "
       "right. Arrows go up from Part II to Part III, and diagonally from Part II to Part IV. No arrow leaves Part "
       "III, Part IV or Part V.")


@figure("f6-front-chapter-graph", size=(FULL, 3.1), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["I"][1]):
        c.text((x0 + 0.2 + 3.8 * i, y0 + 0.3), ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    # Part II to Part V, across the middle row
    y = Y["II"] + 0.5
    c.arrow((BOX["II"][2] + gap, y), (BOX["V"][0] - gap, y), width=0.6)
    # Part II to Part III, straight up
    xv = BOX["II"][0] + 5.5
    c.arrow((xv, BOX["II"][3] + gap), (xv, BOX["III"][1] - gap), width=0.6)
    # Part II to Part IV, up and to the right
    c.arrow((BOX["II"][2] - 1.5, BOX["II"][3] + gap), (BOX["IV"][0] + 1.5, BOX["IV"][1] - gap), width=0.6)
