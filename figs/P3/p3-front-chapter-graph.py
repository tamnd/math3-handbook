"""P3, front matter, fig:p3-chapter-graph. The four parts of P3, the chapters in each, and the arrows between the
parts.

An arrow from one part to another says that the second part uses the first. The program finds the uses of one part by
another from the list of chapter prerequisites below, and checks that they form no cycle. It draws only the arrows that
do not follow from a chain of others (the transitive reduction), and checks that the drawn arrows give back every use.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I Foundations and the strong law", ["1 Probability on measure ground",
                                                   "2 Expectation and the limit theorems",
                                                   "3 Independence and the 0-1 laws", "4 The strong law in general"]),
    "II": ("Part II Limits in law", ["5 Weak convergence and Prokhorov", "6 Characteristic functions",
                                     "7 The Lindeberg-Feller theorem", "8 Large deviations and Cramér"]),
    "III": ("Part III Conditioning and martingales", ["9 Conditional expectation", "10 Martingales and stopping",
                                                     "11 Martingale convergence"]),
    "IV": ("Part IV Processes, a first look", ["12 Markov processes and Poisson", "13 Brownian motion"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the sections of the plan that each chapter cites).
USES = {2: [1], 3: [1, 2], 4: [2, 3], 5: [1, 2], 6: [2, 5], 7: [6], 8: [2, 6], 9: [1, 2], 10: [9],
        11: [2, 3, 4, 10], 12: [9, 10], 13: [3, 7, 10]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle among the chapters
ORDER = ["I", "II", "III", "IV"]
USED = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
assert all(ORDER.index(a) < ORDER.index(b) for a, b in USED)   # every use goes forward
REACH_ALL = set(USED)
for _ in ORDER:
    REACH_ALL |= {(a, d) for a, b in REACH_ALL for c, d in REACH_ALL if b == c}
ARROWS = sorted((a, b) for a, b in USED
                if not any((a, m) in REACH_ALL and (m, b) in REACH_ALL for m in ORDER))
assert ARROWS == [("I", "II"), ("I", "III"), ("II", "IV"), ("III", "IV")]
# Every use is an arrow or a chain of arrows, so the picture loses nothing.
REACH = set(ARROWS)
for _ in ORDER:
    REACH |= {(a, d) for a, b in REACH for c, d in REACH if b == c}
assert USED <= REACH
# Parts II and III do not use each other, so a reader can take either first.
assert ("II", "III") not in REACH and ("III", "II") not in REACH
CORE = {"I", "III"}

W, LINE, TOP, GAP, XGAP = 8.6, 0.5, 0.62, 0.8, 0.8


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


# I and II on the top row, III and IV under them; the tops of the boxes of a row are level.
ROW_H = max(height(p) for p in PARTS)
X = {"I": 0.0, "II": W + XGAP, "III": 0.0, "IV": W + XGAP}
Y1 = {"I": 2 * ROW_H + GAP, "II": 2 * ROW_H + GAP, "III": ROW_H, "IV": ROW_H}
BOX = {p: (X[p], Y1[p] - height(p), X[p] + W, Y1[p]) for p in PARTS}
for p, q in [(p, q) for p in PARTS for q in PARTS if p < q]:   # no two boxes overlap
    a, b = BOX[p], BOX[q]
    assert a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1], (p, q)

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I "
       "is at the top left and Part II at the top right. Part III is below Part I and Part IV is below Part II. "
       "Parts I and III are shaded as the core. Arrows go from Part I right to Part II, down from Part I to "
       "Part III, down from Part II to Part IV, and from Part III right to Part IV.")
H_IN = 2.05


@figure("p3-front-chapter-graph", size=(FULL, H_IN), alt=ALT)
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
        else:   # down a column
            assert ax0 == bx0
            x = (ax0 + ax1) / 2
            c.arrow((x, ay0 - gap), (x, by1 + gap), width=0.6)
