"""T4, front matter, fig:t4-chapter-graph. The five parts of T4, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other four parts. An arrow between two upper parts says that
a chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below: it draws the arrows that no path of other arrows already gives, checks that every part uses
Part I, and checks that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Curves and the group law", ["1 Plane cubics", "2 The group law"]),
    "II": ("Part II  Rational points", ["3 Torsion points", "4 Heights and Mordell's theorem", "5 Ranks by 2-descent"]),
    "III": ("Part III  Curves over finite fields", ["6 Hasse's bound", "7 Cryptography and factoring"]),
    "IV": ("Part IV  Complex curves, endomorphisms", ["8 Complex tori", "9 Isogenies", "10 Complex multiplication"]),
    "V": ("Part V  Two famous problems", ["11 Congruent numbers", "12 L-functions and modularity"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses, from the section plans of docs/plan/41_t4.md, Section 3.
USES = {2: [1], 3: [1, 2], 4: [2, 3], 5: [3, 4], 6: [2, 3], 7: [2, 6], 8: [2, 3], 9: [3, 4, 6, 8],
        10: [8, 9], 11: [2, 5, 6], 12: [4, 5, 6, 8]}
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


def closure(chapters):
    """The chapters together with every chapter that they use, directly or through others."""
    out, todo = set(chapters), list(chapters)
    while todo:
        for u in USES.get(todo.pop(), []):
            if u not in out:
                out.add(u)
                todo.append(u)
    return out


# Draw an arrow only when no path through the other arrows gives it.
ARROWS = [e for e in UPPER if not reaches([f for f in UPPER if f != e], *e)]
assert sorted(ARROWS) == sorted([("II", "III"), ("III", "IV"), ("IV", "V")])
assert all(reaches(ARROWS, a, b) for a, b in UPPER)   # every use is shown by a path of arrows
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward
# The reading paths of the front matter contain every chapter that they use.
PATHS = {"core": {1, 2, 3, 4}, "rational points": {1, 2, 3, 4, 5, 6, 8, 11, 12},
         "cryptography": {1, 2, 3, 4, 6, 7, 8, 9}, "complex multiplication": {1, 2, 3, 4, 5, 6, 8, 9, 10, 12},
         "one semester": {1, 2, 3, 4, 5, 6, 7, 11}}
assert all(closure(p) == p for p in PATHS.values())

W, LINE, TOP = 8.0, 0.5, 0.62
X = {"II": 0.0, "III": 9.2, "IV": 0.0, "V": 9.2}
Y = {"II": 1.55, "III": 1.55, "IV": 4.4, "V": 4.4}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


BOX = {p: (X[p], Y[p], X[p] + W, Y[p] + height(p)) for p in X}
BOX["I"] = (0.0, 0.0, 17.2, 1.15)
assert BOX["II"][3] < BOX["IV"][1] and BOX["III"][3] < BOX["V"][1]   # the rows do not overlap

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other four parts. Above it, Part II is on the left and Part III on "
       "the right, with an arrow from Part II to Part III. In the top row, Part IV is on the left and Part V on the "
       "right. An arrow goes diagonally up from Part III to Part IV, and an arrow goes right from Part IV to Part V, "
       "so the arrows form the chain from Part II through Part V.")


@figure("t4-front-chapter-graph", size=(FULL, 3.0), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["I"][1]):
        c.text((x0 + 0.2 + 5.7 * i, y0 + 0.3), ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    # Part II to Part III, across the middle row, at the height of the shorter box
    y = Y["III"] + 0.5
    c.arrow((BOX["II"][2] + gap, y), (BOX["III"][0] - gap, y), width=0.6)
    # Part IV to Part V, across the top row
    y = Y["V"] + 0.5
    c.arrow((BOX["IV"][2] + gap, y), (BOX["V"][0] - gap, y), width=0.6)
    # Part III to Part IV, up and to the left
    c.arrow((BOX["III"][0] + 1.5, BOX["III"][3] + gap), (BOX["IV"][2] - 1.5, BOX["IV"][1] - gap), width=0.6)
