"""C4, front matter, fig:c4-chapter-graph. The five parts of C4, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other four parts. An arrow between two upper parts says that
a chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below: it draws the arrows that no path of other arrows already gives, checks that every part uses
Part I, and checks that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Convexity", ["1 Convex sets and separation", "2 Convex functions"]),
    "II": ("Part II  Optimality and duality", ["3 Optimality and the KKT theorem", "4 Lagrange duality",
                                               "5 Linear programming"]),
    "III": ("Part III  Methods for smooth problems", ["6 Gradient descent", "7 Nesterov acceleration",
                                                       "8 Newton and quasi-Newton"]),
    "IV": ("Part IV  Constraints and nonsmoothness", ["9 Interior point methods", "10 Proximal methods"]),
    "V": ("Part V  Large scale and nonconvex", ["11 Stochastic gradient methods", "12 Nonconvex optimization"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 3, 4], 6: [2], 7: [6], 8: [2, 6], 9: [3, 4, 5, 8],
        10: [1, 2, 6, 7], 11: [2, 6], 12: [3, 6, 8, 11]}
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
assert sorted(ARROWS) == sorted([("II", "IV"), ("II", "V"), ("III", "IV"), ("III", "V")])
assert all(reaches(ARROWS, a, b) for a, b in UPPER)   # every use is shown by a path of arrows
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

W, LINE, TOP = 7.5, 0.5, 0.62
ROWS = [["II", "III"], ["IV", "V"]]   # the lower and the upper row of boxes, each from left to right
X = {"II": 0.0, "III": 8.8, "IV": 0.0, "V": 8.8}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


ROW_H = [max(height(p) for p in row) for row in ROWS]   # the boxes of one row have one height
Y = {p: 1.55 for p in ROWS[0]}
Y.update({p: 1.55 + ROW_H[0] + 1.0 for p in ROWS[1]})
BOX = {p: (X[p], Y[p], X[p] + W, Y[p] + ROW_H[r]) for r, row in enumerate(ROWS) for p in row}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)
assert BOX["II"][3] < BOX["IV"][1] and BOX["III"][3] < BOX["V"][1]   # the rows do not overlap
# Where an arrow leaves or meets a box, as a fraction of its width: the arrows straight up start at the middle, and
# the two that cross start and end nearer the inner sides, so that they do not touch the straight ones.
AT = {("II", "IV"): (0.5, 0.5), ("III", "V"): (0.5, 0.5), ("II", "V"): (0.8, 0.2), ("III", "IV"): (0.2, 0.8)}
assert set(AT) == set(ARROWS)

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other four parts. Above it, Part II is on the left and Part III on the "
       "right. In the top row, Part IV is on the left and Part V on the right. Arrows go straight up from Part II to "
       "Part IV and from Part III to Part V, and two arrows that cross go from Part II to Part V and from Part III to "
       "Part IV.")


@figure("c4-front-chapter-graph", size=(FULL, 3.4), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["I"][1]):
        c.text((x0 + 0.2 + 8.8 * i, y0 + 0.3), ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    for a, b in ARROWS:
        fa, fb = AT[(a, b)]
        c.arrow((BOX[a][0] + fa * W, BOX[a][3] + gap), (BOX[b][0] + fb * W, BOX[b][1] - gap), width=0.6)
