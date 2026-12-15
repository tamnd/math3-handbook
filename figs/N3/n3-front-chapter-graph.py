"""N3, front matter, fig:n3-chapter-graph. The five parts of N3, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that the second part uses the first. The program finds the uses of one part by
another from the list of chapter prerequisites below, and checks that they form no cycle. It draws only the arrows that
do not follow from a chain of two others (the transitive reduction), and checks that the drawn arrows give back every
use by such chains.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", ["1 Metric spaces", "2 Open and closed sets", "3 Completeness"]),
    "II": ("Part II", ["4 Compactness", "5 Continuous maps", "6 Connectedness"]),
    "III": ("Part III", ["7 Normed spaces and C(K)", "8 Contractions", "9 Baire category", "10 Arzelà-Ascoli"]),
    "IV": ("Part IV", ["11 Derivatives", "12 Bounded variation", "13 Lebesgue's criterion"]),
    "V": ("Part V", ["14 Stone-Weierstrass"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index), apart from the chapter before it when that
# chapter is in the same part.
USES = {2: [1], 3: [1, 2], 4: [2, 3], 5: [2, 4], 6: [2, 5], 7: [3, 4, 5], 8: [3, 6, 7], 9: [2, 3, 7], 10: [4, 5, 7],
        11: [6, 7, 8], 12: [4, 5, 7], 13: [3, 4, 9, 12], 14: [4, 7, 10]}
ORDER = ["I", "II", "III", "IV", "V"]
USED = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
assert USED == {("I", "II"), ("I", "III"), ("I", "IV"), ("II", "III"), ("II", "IV"), ("II", "V"), ("III", "IV"),
                ("III", "V")}
assert all(ORDER.index(a) < ORDER.index(b) for a, b in USED)   # no cycle: every use goes forward
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in USED and (m, b) in USED for m in ORDER))
assert ARROWS == [("I", "II"), ("II", "III"), ("III", "IV"), ("III", "V")]
# Every use is an arrow or a chain of arrows, so the picture loses nothing.
REACH = set(ARROWS)
for _ in ORDER:
    REACH |= {(a, d) for a, b in REACH for c, d in REACH if b == c}
assert USED <= REACH

W, LINE, TOP, GAP = 4.7, 0.5, 0.62, 0.7
X = {"I": 0.0, "II": 0.0, "III": 5.6, "IV": 11.2, "V": 11.2}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


Y0 = {"II": 0.0}
Y0["I"] = height("II") + GAP
TOTAL = Y0["I"] + height("I")
Y0["III"] = TOTAL / 2 - height("III") / 2
Y0["IV"] = TOTAL - height("IV")
Y0["V"] = 0.6
BOX = {p: (X[p], Y0[p], X[p] + W, Y0[p] + height(p)) for p in PARTS}
# The heights of the three horizontal arrows: each must meet the sides of both of its boxes.
Y_ARROW = {("II", "III"): (BOX["II"][3] + BOX["III"][1]) / 2, ("III", "IV"): (BOX["III"][3] + BOX["IV"][1]) / 2,
           ("III", "V"): (BOX["III"][1] + BOX["V"][3]) / 2}
for (a, b), y in Y_ARROW.items():
    assert max(BOX[a][1], BOX[b][1]) + 0.15 < y < min(BOX[a][3], BOX[b][3]) - 0.15, (a, b)

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Parts I and "
       "II are on the left, Part I above Part II. Part III is in the middle. Parts IV and V are on the right, Part IV "
       "above Part V. Arrows go from Part I down to Part II, from Part II to Part III, and from Part III to Parts IV "
       "and V.")


@figure("n3-front-chapter-graph", size=(FULL, 2.0), alt=ALT)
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
        if (a, b) == ("I", "II"):
            x = W / 2
            c.arrow((x, BOX["I"][1] - gap), (x, BOX["II"][3] + gap), width=0.6)
            continue
        y = Y_ARROW[(a, b)]
        c.arrow((BOX[a][2] + gap, y), (BOX[b][0] - gap, y), width=0.6)
