"""N6, front matter, fig:n6-chapter-graph. The five parts of N6, the chapters in each, and the arrows between the
parts.

An arrow from one part to another says that the second part uses the first. The program finds the uses of one part by
another from the list of chapter prerequisites below, and checks that they form no cycle. It draws only the arrows that
do not follow from a chain of others (the transitive reduction), and checks that the drawn arrows give back every use.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I Measures", ["1 Why the Riemann integral is not enough", "2 Sigma-algebras and measures",
                              "3 Outer measure and Lebesgue measure"]),
    "II": ("Part II The integral", ["4 Measurable functions", "5 The Lebesgue integral",
                                    "6 Monotone and dominated convergence"]),
    "III": ("Part III Products, spaces and derivatives", ["7 Product measures and Fubini-Tonelli",
                                                         "8 $L^p$ spaces", "9 Signed measures and Radon-Nikodym"]),
    "IV": ("Part IV Differentiation in $\\mathbb{R}^n$", ["10 Maximal functions and differentiation",
                                                         "11 Change of variables"]),
    "V": ("Part V Measures on spaces", ["12 Radon measures and Riesz", "13 Hausdorff measure and dimension"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index in the plan).
USES = {2: [1], 3: [2], 4: [2, 3], 5: [4], 6: [5], 7: [2, 6], 8: [6, 7], 9: [6, 8], 10: [3, 7, 8],
        11: [3, 6, 10], 12: [3, 6, 8], 13: [2, 3, 4]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle among the chapters
ORDER = ["I", "II", "III", "IV", "V"]
USED = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
assert all(ORDER.index(a) < ORDER.index(b) for a, b in USED)   # every use goes forward
REACH_ALL = set(USED)
for _ in ORDER:
    REACH_ALL |= {(a, d) for a, b in REACH_ALL for c, d in REACH_ALL if b == c}
ARROWS = sorted((a, b) for a, b in USED
                if not any((a, m) in REACH_ALL and (m, b) in REACH_ALL for m in ORDER))
assert ARROWS == [("I", "II"), ("II", "III"), ("III", "IV"), ("III", "V")]
# Every use is an arrow or a chain of arrows, so the picture loses nothing.
REACH = set(ARROWS)
for _ in ORDER:
    REACH |= {(a, d) for a, b in REACH for c, d in REACH if b == c}
assert USED <= REACH
CORE = {"I", "II"}

W, LINE, TOP, GAP, XGAP = 8.6, 0.5, 0.62, 0.8, 0.8


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


# I and II on the top row; III under II; IV to the left of III; V under III.
ROW_H = max(height(p) for p in PARTS)
X = {"I": 0.0, "II": W + XGAP, "III": W + XGAP, "IV": 0.0, "V": W + XGAP}
Y1 = {"I": 3 * ROW_H + 2 * GAP, "II": 3 * ROW_H + 2 * GAP, "III": 2 * ROW_H + GAP, "IV": 2 * ROW_H + GAP,
      "V": ROW_H}
BOX = {p: (X[p], Y1[p] - height(p), X[p] + W, Y1[p]) for p in PARTS}
for p, q in [(p, q) for p in PARTS for q in PARTS if p < q]:   # no two boxes overlap
    a, b = BOX[p], BOX[q]
    assert a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1], (p, q)

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I "
       "is at the top left and Part II at the top right; both are shaded as the core. Part III is below Part II, "
       "Part IV is to the left of Part III, and Part V is below Part III. Arrows go from Part I right to Part II, "
       "down from Part II to Part III, left from Part III to Part IV, and down from Part III to Part V.")
H_IN = 2.75


@figure("n6-front-chapter-graph", size=(FULL, H_IN), alt=ALT)
def chapter_graph(c):
    for p, (name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        core = p in CORE
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else "white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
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
