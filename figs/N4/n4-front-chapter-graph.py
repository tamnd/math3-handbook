"""N4, front matter, fig:n4-chapter-graph. The four parts of N4, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that the second part uses the first. The program finds the uses of one part by
another from the list of chapter prerequisites below, and checks that they form no cycle. It draws only the arrows that
do not follow from a chain of two others (the transitive reduction), and checks that the drawn arrows give back every
use by such chains.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I Solutions", ["1 First-order equations", "2 Linear systems", "3 Existence and uniqueness",
                               "4 Dependence on data"]),
    "II": ("Part II Linear equations", ["5 Variable coefficients", "6 Series solutions", "7 Boundary value problems",
                                        "8 Sturm-Liouville theory"]),
    "III": ("Part III Stability", ["9 Linearization", "10 Lyapunov functions"]),
    "IV": ("Part IV The plane", ["11 The phase plane", "12 Poincaré-Bendixson"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index in the plan).
USES = {2: [1], 3: [1], 4: [1, 3], 5: [2, 3, 4], 6: [5], 7: [5], 8: [5, 7], 9: [2, 3, 4], 10: [9], 11: [3, 9, 10],
        12: [5, 11]}
ORDER = ["I", "II", "III", "IV"]
USED = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
assert USED == {("I", "II"), ("I", "III"), ("I", "IV"), ("II", "IV"), ("III", "IV")}
assert all(ORDER.index(a) < ORDER.index(b) for a, b in USED)   # no cycle: every use goes forward
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in USED and (m, b) in USED for m in ORDER))
assert ARROWS == [("I", "II"), ("I", "III"), ("II", "IV"), ("III", "IV")]
# Every use is an arrow or a chain of arrows, so the picture loses nothing.
REACH = set(ARROWS)
for _ in ORDER:
    REACH |= {(a, d) for a, b in REACH for c, d in REACH if b == c}
assert USED <= REACH

W, LINE, TOP, GAP = 5.0, 0.5, 0.62, 0.7
X = {"I": 0.0, "II": 5.8, "III": 5.8, "IV": 11.6}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


# Part II above Part III in the middle column; Parts I and IV beside them, low enough to reach Part III.
Y0 = {"III": 0.0}
Y0["II"] = height("III") + GAP
TOTAL = Y0["II"] + height("II")
Y0["I"] = 1.2
Y0["IV"] = 1.2
BOX = {p: (X[p], Y0[p], X[p] + W, Y0[p] + height(p)) for p in PARTS}
assert BOX["I"][3] <= TOTAL and BOX["IV"][3] <= TOTAL
# Each arrow is horizontal, at the middle of the heights that its two boxes share.
Y_ARROW = {}
for a, b in ARROWS:
    lo, hi = max(BOX[a][1], BOX[b][1]), min(BOX[a][3], BOX[b][3])
    assert hi - lo > 0.4, (a, b)
    Y_ARROW[(a, b)] = (lo + hi) / 2
assert Y_ARROW[("I", "III")] == Y_ARROW[("III", "IV")]

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is on "
       "the left. Part II and Part III are in the middle, Part II above Part III. Part IV is on the right. Arrows go "
       "from Part I to Parts II and III, and from Parts II and III to Part IV.")
H_IN = 2.0


@figure("n4-front-chapter-graph", size=(FULL, H_IN), alt=ALT)
def chapter_graph(c):
    for p, (name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    for a, b in ARROWS:
        y = Y_ARROW[(a, b)]
        c.arrow((BOX[a][2] + gap, y), (BOX[b][0] - gap, y), width=0.6)
