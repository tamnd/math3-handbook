"""A1, front matter, fig:a1-chapter-graph. The five parts of A1, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other four parts. An arrow between two upper parts says that
a chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below: it draws an arrow for every use between two upper parts, checks that every part uses Part I, and
checks that the arrows form no cycle.

The list leaves out three uses that the Prerequisites sections name as recalled or as a remark only. Chapter 8 recalls
in its section on diagonalization what it needs of the change of basis of Chapter 6. Chapter 9 names the spectral
theorem of Chapter 12 for one remark in its section on the Laplacian. Chapter 13 uses least squares of Chapter 11 in
its section on the pseudoinverse, and that section recalls what it needs. The first and the third would add no arrow,
since Part II already points to Part III and Part IV to Part V. The second would point backwards, from Part V to
Part III.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Vectors and systems", ["1 Vectors", "2 Systems of linear equations", "3 Matrices"]),
    "II": ("Part II  Spaces and maps", ["4 Vector spaces and subspaces", "5 Independence, basis and dimension",
                                        "6 Linear maps"]),
    "III": ("Part III  Determinants and eigenvalues", ["7 Determinants", "8 Eigenvalues and eigenvectors",
                                                       "9 Markov chains, graphs and ODEs"]),
    "IV": ("Part IV  Orthogonality", ["10 Inner products and orthogonality", "11 Least squares"]),
    "V": ("Part V  Symmetric matrices and the SVD", ["12 Symmetric matrices", "13 The singular value decomposition",
                                                     "14 Data and principal components"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
assert sorted(PART_OF) == list(range(1, 15))
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [3, 4, 5], 7: [1, 2, 3], 8: [3, 4, 5, 7], 9: [3, 4, 8],
        10: [1, 2, 3, 4, 5, 7], 11: [3, 4, 5, 7, 10], 12: [2, 3, 7, 8, 10], 13: [3, 5, 8, 10, 12],
        14: [3, 10, 11, 12, 13]}
assert all(u < c for c, us in USES.items() for u in us)   # a chapter uses only chapters before it
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV", "V"}   # every part uses Part I
ARROWS = [(a, b) for a, b in ALL if a != "I"]
# Each upper part uses every upper part before it.
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("II", "V"), ("III", "IV"), ("III", "V"), ("IV", "V")])
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

W, LINE, TOP = 7.7, 0.5, 0.62
ROWS = [["II", "III"], ["IV", "V"]]   # the lower and the upper row of boxes, each from left to right
X = {"II": 0.0, "III": 8.6, "IV": 0.0, "V": 8.6}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


ROW_H = [max(height(p) for p in row) for row in ROWS]   # the boxes of one row have one height
Y = {p: 1.55 for p in ROWS[0]}
Y.update({p: 1.55 + ROW_H[0] + 1.0 for p in ROWS[1]})
BOX = {p: (X[p], Y[p], X[p] + W, Y[p] + ROW_H[r]) for r, row in enumerate(ROWS) for p in row}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)
assert BOX["II"][3] < BOX["IV"][1] and BOX["III"][3] < BOX["V"][1]   # the rows do not overlap
X_I = [0.2, 3.0, 8.8]   # where the chapters of Part I start in its band; Chapter 3 lines up with Part III
# Where an arrow that goes up leaves or meets a box, as a fraction of its width: the arrows straight up start at the
# middle, and the two that cross start and end nearer the inner sides, so that they do not touch the straight ones.
# The arrows within a row go across, from the right side of the left box to the left side of the right box.
AT = {("II", "IV"): (0.5, 0.5), ("III", "V"): (0.5, 0.5), ("II", "V"): (0.8, 0.2), ("III", "IV"): (0.2, 0.8)}
ACROSS = [("II", "III"), ("IV", "V")]
assert set(AT) | set(ACROSS) == set(ARROWS)

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other four parts. Above it, Part II is on the left and Part III on the "
       "right, with an arrow from Part II to Part III. In the top row, Part IV is on the left and Part V on the right, "
       "with an arrow from Part IV to Part V. Arrows go straight up from Part II to Part IV and from Part III to "
       "Part V, and two arrows that cross go from Part II to Part V and from Part III to Part IV.")


@figure("a1-front-chapter-graph", size=(FULL, 3.4), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["I"][1]):
        c.text((x0 + X_I[i], y0 + 0.3), ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    for a, b in ACROSS:   # within a row: across, at the middle of the boxes
        y = (BOX[a][1] + BOX[a][3]) / 2
        c.arrow((BOX[a][2] + gap, y), (BOX[b][0] - gap, y), width=0.6)
    for a, b in AT:
        fa, fb = AT[(a, b)]
        c.arrow((BOX[a][0] + fa * W, BOX[a][3] + gap), (BOX[b][0] + fb * W, BOX[b][1] - gap), width=0.6)
