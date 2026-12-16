"""N5, front matter, fig:n5-chapter-graph. The four parts of N5, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that the second part uses the first. The program finds the uses of one part by
another from the list of chapter prerequisites below, and checks that they form no cycle. It draws only the arrows that
do not follow from a chain of two others (the transitive reduction), and checks that the drawn arrows give back every
use by such chains.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", ["1 Holomorphic functions", "2 Power series", "3 Cauchy's theorem", "4 The integral formula"]),
    "II": ("Part II", ["5 Laurent series", "6 Residues", "7 The argument principle"]),
    "III": ("Part III", ["8 Harmonic functions", "9 Conformal maps", "10 Riemann mapping"]),
    "IV": ("Part IV", ["11 Entire functions", "12 Gamma and zeta", "13 Elliptic functions"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index), apart from the chapter before it when that
# chapter is in the same part.
USES = {2: [1], 3: [1, 2], 4: [2, 3], 5: [2, 4], 6: [4, 5], 7: [4, 6], 8: [3, 4], 9: [1, 4, 8], 10: [3, 4, 7, 9],
        11: [2, 4, 5, 6], 12: [3, 6, 8, 11], 13: [4, 5, 6, 9]}
ORDER = ["I", "II", "III", "IV"]
USED = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
assert USED == {("I", "II"), ("I", "III"), ("I", "IV"), ("II", "III"), ("II", "IV"), ("III", "IV")}
assert all(ORDER.index(a) < ORDER.index(b) for a, b in USED)   # no cycle: every use goes forward
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in USED and (m, b) in USED for m in ORDER))
assert ARROWS == [("I", "II"), ("II", "III"), ("III", "IV")]
# Every use is an arrow or a chain of arrows, so the picture loses nothing.
REACH = set(ARROWS)
for _ in ORDER:
    REACH |= {(a, d) for a, b in REACH for c, d in REACH if b == c}
assert USED <= REACH

W, LINE, TOP, GAP, HGAP = 5.4, 0.5, 0.62, 0.7, 1.4
H = TOP + LINE * max(len(chs) for _, chs in PARTS.values()) + 0.2
# Parts I and II in the top row, Parts IV and III in the bottom row, so that the arrows go round in a U.
X = {"I": 0.0, "II": W + HGAP, "III": W + HGAP, "IV": 0.0}
Y0 = {"I": H + GAP, "II": H + GAP, "III": 0.0, "IV": 0.0}
BOX = {p: (X[p], Y0[p], X[p] + W, Y0[p] + H) for p in PARTS}
assert BOX["I"][2] < BOX["II"][0] and BOX["IV"][2] < BOX["III"][0] and BOX["III"][3] < BOX["II"][1]

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Parts I and "
       "II are in the top row, Part I on the left. Parts IV and III are in the bottom row, Part IV on the left. "
       "Arrows go from Part I right to Part II, from Part II down to Part III, and from Part III left to Part IV.")


@figure("n5-front-chapter-graph", size=(FULL * 0.8, 2.3), alt=ALT)
def chapter_graph(c):
    for p, (name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    y_top = Y0["I"] + H / 2
    c.arrow((BOX["I"][2] + gap, y_top), (BOX["II"][0] - gap, y_top), width=0.6)
    x_right = X["II"] + W / 2
    c.arrow((x_right, BOX["II"][1] - gap), (x_right, BOX["III"][3] + gap), width=0.6)
    y_bottom = H / 2
    c.arrow((BOX["III"][0] - gap, y_bottom), (BOX["IV"][2] + gap, y_bottom), width=0.6)
