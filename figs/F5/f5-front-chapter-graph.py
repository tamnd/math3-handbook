"""F5, front matter, fig:f5-chapter-graph. The four parts of F5, the chapters in each, and the arrows between the
parts.

An arrow from one part to another says that the second part uses the first. The program finds the uses of one part by
another from the list of chapter prerequisites below, and checks that they form no cycle. It draws only the arrows that
do not follow from a chain of others (the transitive reduction), and checks that the drawn arrows give back every use.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I Models of computation", ["1 Register machines", "2 Turing machines", "3 Primitive recursion",
                                           "4 Partial recursive functions", "5 The λ-calculus"]),
    "II": ("Part II Undecidability", ["6 The halting problem", "7 Reductions and Rice's theorem",
                                      "8 Computably enumerable sets"]),
    "III": ("Part III Logic and the hierarchy", ["9 Incompleteness", "10 The arithmetical hierarchy",
                                                 "11 Degrees and priority"]),
    "IV": ("Part IV Information, equations and time", ["12 Kolmogorov complexity", "13 Hilbert's tenth problem",
                                                       "14 Time, P and NP"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses: the chapters whose statements its sections cite, as merged.
USES = {2: [1], 3: [1], 4: [1, 2, 3], 5: [1, 3, 4], 6: [1, 2, 3, 4], 7: [1, 2, 6], 8: [4, 5, 6, 7], 9: [1, 6, 7, 8],
        10: [1, 3, 4, 6, 7, 8, 9], 11: [1, 6, 7, 8, 9, 10], 12: [1, 2, 6, 7, 8, 9, 10, 11], 13: [1, 6, 8, 9],
        14: [1, 2, 4, 6, 7, 8, 10, 12]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle among the chapters
ORDER = ["I", "II", "III", "IV"]
USED = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
assert all(ORDER.index(a) < ORDER.index(b) for a, b in USED)   # every use goes forward
REACH_ALL = set(USED)
for _ in ORDER:
    REACH_ALL |= {(a, d) for a, b in REACH_ALL for c, d in REACH_ALL if b == c}
ARROWS = sorted((a, b) for a, b in USED
                if not any((a, m) in REACH_ALL and (m, b) in REACH_ALL for m in ORDER))
assert ARROWS == [("I", "II"), ("II", "III"), ("III", "IV")]
# Every use is an arrow or a chain of arrows, so the picture loses nothing.
REACH = set(ARROWS)
for _ in ORDER:
    REACH |= {(a, d) for a, b in REACH for c, d in REACH if b == c}
assert USED <= REACH

W, LINE, TOP, GAP, XGAP = 8.6, 0.5, 0.7, 0.8, 0.8


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


# The parts snake in two columns: I and II on top, III under II, IV to the left of III.
ROW1 = max(height(p) for p in ("I", "II"))
ROW2 = max(height(p) for p in ("III", "IV"))
X = {"I": 0.0, "II": W + XGAP, "III": W + XGAP, "IV": 0.0}
Y1 = {"I": ROW1 + GAP + ROW2, "II": ROW1 + GAP + ROW2, "III": ROW2, "IV": ROW2}
BOX = {p: (X[p], Y1[p] - height(p), X[p] + W, Y1[p]) for p in PARTS}
for p, q in [(p, q) for p in PARTS for q in PARTS if p < q]:   # no two boxes overlap
    a, b = BOX[p], BOX[q]
    assert a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1], (p, q)
assert min(b[1] for b in BOX.values()) >= 0

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I, "
       "with five chapters, is at the top left and Part II at the top right. Part III is below Part II, and Part IV "
       "is to the left of Part III, below Part I. Arrows go from Part I right to Part II, down from Part II to Part "
       "III, and left from Part III to Part IV.")
H_IN = 2.3


@figure("f5-front-chapter-graph", size=(FULL, H_IN), alt=ALT)
def chapter_graph(c):
    for p, (name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 0.2, y1 - 0.36), r"\strut " + name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), r"\strut " + ch, pos="right")
    gap = 0.08
    for a, b in ARROWS:
        (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = BOX[a], BOX[b]
        if ay1 == by1 and ax1 < bx0:   # same row, left to right: at the middle of the heights the two boxes share
            y = (max(ay0, by0) + min(ay1, by1)) / 2
            c.arrow((ax1 + gap, y), (bx0 - gap, y), width=0.6)
        elif ax0 == bx0:   # down a column
            x = (ax0 + ax1) / 2
            c.arrow((x, ay0 - gap), (x, by1 + gap), width=0.6)
        else:   # same row, right to left
            y = (max(ay0, by0) + min(ay1, by1)) / 2
            c.arrow((ax0 - gap, y), (bx1 + gap, y), width=0.6)
