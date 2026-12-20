"""C5, front matter, fig:c5-chapter-graph. The four parts of C5, the chapters in each, and the arrows between the parts.

The chapter uses below come from the chapter entries of docs/plan/44_c5.md, Section 3. The program checks that they
form no cycle and finds their transitive reduction. It models the sections where a reading path uses part of a
chapter, and it checks that every reading path of the front matter is closed under the uses. Every part uses Part I,
so Part I sits as a band under the other three parts. An arrow between two upper parts says that a chapter of the
second part uses a chapter of the first; the program draws the arrows that no path of other arrows already gives.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Data as matrices", 2: "Linear models in practice", 3: "Principal components",
          4: "Ridge regression and the lasso", 5: "Classification", 6: "Model selection and cross-validation",
          7: "k-means and hierarchical clustering", 8: "Mixture models and the EM algorithm",
          9: "Spectral clustering", 10: "Random projections", 11: "Kernel methods", 12: "Matrix completion"}
PARTS = {"I": ("Part I  Data and linear models", [1, 2, 3, 4]), "II": ("Part II  Prediction", [5, 6]),
         "III": ("Part III  Clustering", [7, 8, 9]), "IV": ("Part IV  High dimensions", [10, 11, 12])}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in chs}
assert sorted(PART_OF) == list(range(1, 13))
# The chapters that each chapter uses, from the plan. 5.5 IRLS uses 2.6; 6.1 refits the cars of 2.3, 6.2 and 6.3 use
# ridge (4.2) and nearest neighbours (5.6); 8.5 uses Lloyd (7.3) and 8.6 BIC (6.4); 9.5 runs k-means; 10.1 starts
# from principal components and 10.7 from nearest neighbours; 11 uses ridge regression (4), the tumours and logistic
# fits of 5, cross-validation (6) and random projections (10); 12.3 uses soft thresholding (4.3) and 3.4.
USES = {1: [], 2: [1], 3: [1], 4: [1], 5: [1, 2], 6: [1, 2, 4, 5], 7: [1], 8: [1, 6, 7], 9: [1, 7], 10: [1, 3, 5],
        11: [1, 3, 4, 5, 6, 10], 12: [1, 3, 4]}


def reach(edges, start):
    """The chapters that a path of the given edges (pairs a, b: b uses a) leads to from start, start included."""
    seen, todo = {start}, [start]
    while todo:
        x = todo.pop()
        for a, b in edges:
            if a == x and b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


USED = {(a, b) for b, us in USES.items() for a in us}
assert all(a < b for a, b in USED)   # every use points back to an earlier chapter, so there is no cycle
# The transitive reduction: a use that no path of other uses gives.
ARROWS = sorted(e for e in USED if e[1] not in reach(USED - {e}, e[0]))
assert ARROWS == sorted([(1, 2), (1, 3), (1, 4), (2, 5), (4, 6), (5, 6), (1, 7), (6, 8), (7, 8), (7, 9), (3, 10),
                         (5, 10), (6, 11), (10, 11), (3, 12), (4, 12)])
assert all(b in reach(ARROWS, a) for a, b in USED)   # the reduction gives back every use

# Sections. By default a section uses the one before it, and the first section uses the chapters of the chapter.
# SEC_USES overrides this where a reading path takes part of a chapter: Chapter 6 enters Chapter 8 only in 8.6,
# 8.7 builds on 8.4 and the missing values of 1.5, and Chapter 10 enters Chapter 11 only in 11.7.
NSEC = 7
SEC_USES = {(8, 1): [1], (8, 5): [(8, 4), 7], (8, 6): [(8, 5), 6], (8, 7): [(8, 4), (1, 5)],
            (11, 1): [1, 3, 4, 5, 6], (11, 7): [(11, 6), 10]}


def sec_uses(s):
    if s in SEC_USES:
        return SEC_USES[s]
    n, k = s
    return [(n, k - 1)] if k > 1 else USES[n]


def chapters_of(s):
    """The chapters that the sections of a chapter use, through their own section lists."""
    return {u if isinstance(u, int) else u[0] for u in sec_uses(s)} - {s[0]}


for n in USES:   # the sections of a chapter use exactly the chapters that the chapter uses
    assert set().union(*(chapters_of((n, k)) for k in range(1, NSEC + 1))) == set(USES[n]), n


def sections(chs):
    """All sections of the listed chapters."""
    return {(n, k) for n in chs for k in range(1, NSEC + 1)}


def closed(path):
    """Whether every section of the path has all it uses inside the path. A whole chapter means all its sections."""
    for s in path:
        for u in sec_uses(s):
            if (sections([u]) if isinstance(u, int) else {u}) - path:
                return False
    return True


R = range
PATHS = {
    "core": sections(R(1, 7)),
    "milestone": sections([1, 3]),
    "prediction": sections(R(1, 7)) | {(11, k) for k in R(1, 7)},
    "clustering": sections([1, 3, 7, 9]) | {(8, k) for k in (1, 2, 3, 4, 5, 7)},
    "high dimensions": sections([*R(1, 7), 10, 11, 12]),
    "C12": sections(R(1, 13)),
    "C30": sections([1, 3, 7, 9]),
    "one semester": sections([*R(1, 8), 9]),
}
assert all(closed(p) for p in PATHS.values()), [k for k, p in PATHS.items() if not closed(p)]
# The paths of the plan before this check, and why each of the four was not closed.
assert not closed(sections([1, 2, 3, 4, 6]))              # 6 uses 5
assert not closed(sections([1, 2, 4, 5, 6, 11]))          # 11 uses 3 and 10
assert not closed(sections([1, 3, 7, 8, 9]))              # 8.6 uses 6
assert not closed(sections([1, 3, 4, 10, 11, 12]))        # 10 and 11 use 5, and 11 uses 6

# The arrows between parts.
PART_USES = {(PART_OF[a], PART_OF[b]) for a, b in USED if PART_OF[a] != PART_OF[b]}
assert {q for p, q in PART_USES if p == "I"} == {"II", "III", "IV"}   # every part uses Part I
UPPER = {e for e in PART_USES if e[0] != "I"}
PART_ARROWS = sorted(e for e in UPPER if e[1] not in reach(UPPER - {e}, e[0]))
assert PART_ARROWS == [("II", "III"), ("II", "IV")]
ORDER = ["I", "II", "III", "IV"]
assert all(ORDER.index(p) < ORDER.index(q) for p, q in PART_USES)   # no cycle between parts
# Part III uses Part II only through Section 8.6.
assert {s for n in PARTS["III"][1] for s in sections([n]) if any(
    (u if isinstance(u, int) else u[0]) in PARTS["II"][1] for u in sec_uses(s))} == {(8, 6)}

# Layout. Part I is a band along the bottom with its chapters in two rows. Part II sits above the middle of the band,
# and Parts III and IV sit side by side above it. The two arrows go straight up, where Part II lies under each box.
W, LINE, TOP, GAP = 7.5, 0.5, 0.62, 0.9
WIDTH = 2 * W + 1.3
BAND = (0.0, 0.0, WIDTH, 1.75)
X = {"II": (WIDTH - W) / 2, "III": 0.0, "IV": WIDTH - W}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


Y = {"II": BAND[3] + 0.55}
Y["III"] = Y["IV"] = Y["II"] + height("II") + GAP
BOX = {p: (X[p], Y[p], X[p] + W, Y[p] + height(p)) for p in X}
BOX["I"] = BAND
assert BOX["III"][2] < BOX["IV"][0]   # the upper boxes do not overlap
assert BOX["II"][3] < BOX["III"][1] and BAND[3] < BOX["II"][1]   # the rows do not overlap
ARROW_X = {("II", "III"): X["II"] + 0.15 * W, ("II", "IV"): X["II"] + 0.85 * W}
assert set(ARROW_X) == set(PART_ARROWS)
for (p, q), x in ARROW_X.items():   # each arrow is vertical and starts and ends inside its two boxes
    assert BOX[p][0] + 0.3 < x < BOX[p][2] - 0.3 and BOX[q][0] + 0.3 < x < BOX[q][2] - 0.3
HEIGHT = BOX["III"][3]
# A strut gives every line the same height, so that letters below the line (as in "projections") do not move
# a line up.
STRUT = r"\strut"

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and short titles of its chapters. Part I, "
       "Data and linear models, with Chapters 1 to 4, is a wide shaded band along the bottom, under the other three "
       "parts. Above the middle of the band is Part II, Prediction, with Chapters 5 and 6. In the top row, Part III, "
       "Clustering, with Chapters 7 to 9, is on the left, and Part IV, High dimensions, with Chapters 10 to 12, is on "
       "the right. Two arrows go straight up from Part II, one to Part III and one to Part IV.")


@figure("c5-front-chapter-graph", size=(FULL, round(FULL * HEIGHT / WIDTH, 2)), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BAND
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0] + STRUT, pos="right", color="accent")
    for i, n in enumerate(PARTS["I"][1]):
        col, row = i % 2, i // 2
        c.text((x0 + 0.2 + (W + 1.3) * col, y1 - TOP - LINE * row - 0.15), f"{n} {TITLES[n]}" + STRUT, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name + STRUT, pos="right", color="accent")
        for i, n in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), f"{n} {TITLES[n]}" + STRUT, pos="right")
    gap = 0.08
    for (p, q), x in ARROW_X.items():
        c.arrow((x, BOX[p][3] + gap), (x, BOX[q][1] - gap), width=0.6)
