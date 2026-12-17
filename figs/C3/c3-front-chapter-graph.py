"""C3, front matter, fig:c3-chapter-graph. The five parts of C3, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other four parts. An arrow between two upper parts says that
a chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below: it draws the arrows that no path of other arrows already gives, checks that every part uses
Part I, and checks that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Conditioning and rounding", ["1 Norms and conditioning", "2 Floating point and stability"]),
    "II": ("Part II  Factorizations", ["3 LU and Cholesky", "4 QR and least squares", "5 The SVD"]),
    "III": ("Part III  Eigenvalues", ["6 Perturbation of eigenvalues", "7 The QR algorithm"]),
    "IV": ("Part IV  Sparse matrices", ["8 Sparse direct methods", "9 Classical iteration"]),
    "V": ("Part V  Krylov subspace methods", ["10 Arnoldi and Lanczos", "11 GMRES and its relatives",
                                             "12 Conjugate gradients", "13 Preconditioning"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 4], 6: [1, 5], 7: [4, 6], 8: [1, 3], 9: [1, 8], 10: [1, 4, 6, 7],
        11: [6, 10], 12: [9, 10], 13: [3, 8, 9, 11, 12]}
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
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("III", "V"), ("IV", "V")])
assert all(reaches(ARROWS, a, b) for a, b in UPPER)   # every use is shown by a path of arrows
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

W, LINE, TOP = 7.5, 0.5, 0.62
ROWS = [["II", "IV"], ["III", "V"]]   # the lower and the upper row of boxes, each from left to right
X = {"II": 0.0, "IV": 8.8, "III": 0.0, "V": 8.8}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


ROW_H = [max(height(p) for p in row) for row in ROWS]   # the boxes of one row have one height
Y = {"II": 1.55, "IV": 1.55}
Y.update({p: 1.55 + ROW_H[0] + 0.6 for p in ROWS[1]})
BOX = {p: (X[p], Y[p], X[p] + W, Y[p] + ROW_H[r]) for r, row in enumerate(ROWS) for p in row}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)
assert BOX["II"][3] < BOX["III"][1] and BOX["IV"][3] < BOX["V"][1]   # the rows do not overlap

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other four parts. Above it, Part II is on the left and Part IV on the "
       "right, with an arrow from Part II to Part IV. In the top row, Part III is on the left and Part V on the right, "
       "with an arrow from Part III to Part V. Arrows go straight up from Part II to Part III and from Part IV to "
       "Part V.")


@figure("c3-front-chapter-graph", size=(FULL, 3.2), alt=ALT)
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
        if BOX[a][1] == BOX[b][1]:   # the same row: across, at the middle of the lower box
            y = (BOX[a][1] + min(BOX[a][3], BOX[b][3])) / 2
            c.arrow((BOX[a][2] + gap, y), (BOX[b][0] - gap, y), width=0.6)
        else:   # the same column: straight up
            x = BOX[a][0] + W / 2
            c.arrow((x, BOX[a][3] + gap), (x, BOX[b][1] - gap), width=0.6)
