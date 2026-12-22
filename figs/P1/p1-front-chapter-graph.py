"""P1, front matter, fig:p1-chapter-graph. The four parts of P1, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that the second part uses the first. The program finds the uses of one part by
another from the list of chapter prerequisites below. All uses go forward, and their transitive reduction is the chain
I, II, III, IV. The program checks that the drawn arrows give back every use by chains.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", ["1 Probability spaces", "2 Conditional probability", "3 Random variables", "4 Expectation"]),
    "II": ("Part II", ["5 Discrete distributions", "6 Continuous distributions", "7 Joint distributions",
                       "8 Conditional expectation", "9 Generating functions"]),
    "III": ("Part III", ["10 Laws of large numbers", "11 Central limit theorem"]),
    "IV": ("Part IV", ["12 Markov chains", "13 Simulation"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters of this book that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [1, 3], 5: [2, 3, 4], 6: [1, 2, 3, 4, 5], 7: [1, 2, 3, 4, 5, 6],
        8: [2, 3, 4, 5, 6, 7], 9: [1, 3, 4, 5, 6, 7, 8], 10: [1, 2, 4, 5, 7, 9], 11: [4, 5, 6, 7, 9, 10],
        12: [1, 2, 3, 4, 5, 10],
        13: [3, 4, 5, 6, 7, 10, 11, 12]}
assert sorted(PART_OF) == list(range(1, 14)) and sorted(USES) == list(range(2, 14))
# Each chapter uses only chapters that come before it, so the chapters form no cycle.
assert all(u < c for c, us in USES.items() for u in us)
ORDER = ["I", "II", "III", "IV"]
USED = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
assert USED == {("I", "II"), ("I", "III"), ("I", "IV"), ("II", "III"), ("II", "IV"), ("III", "IV")}
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in USED and (m, b) in USED for m in ORDER))
assert ARROWS == [("I", "II"), ("II", "III"), ("III", "IV")]
# Every use is an arrow or a chain of arrows, so the picture loses nothing.
REACH = set(ARROWS)
for _ in ORDER:
    REACH |= {(a, d) for a, b in REACH for c, d in REACH if b == c}
assert USED <= REACH

LINE, TOP, GAP = 0.5, 0.62, 0.7
W = {"I": 4.8, "II": 5.2, "III": 5.6, "IV": 5.6}
X = {"I": 0.0, "II": 5.5, "III": 11.4, "IV": 11.4}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


def line_y(p, i):
    """The height of the i-th chapter line of part p."""
    return Y0[p] + height(p) - TOP - LINE * i - 0.15


# Parts III and IV are stacked in the right column, with Part III on top. Parts I and II are centred on that column.
Y0 = {"IV": 0.0}
Y0["III"] = height("IV") + GAP
TOTAL = Y0["III"] + height("III")
Y0["II"] = TOTAL / 2 - height("II") / 2
Y0["I"] = TOTAL / 2 - height("I") / 2
BOX = {p: (X[p], Y0[p], X[p] + W[p], Y0[p] + height(p)) for p in PARTS}
Y_ACROSS = {("I", "II"): (max(BOX["I"][1], BOX["II"][1]) + min(BOX["I"][3], BOX["II"][3])) / 2,
            ("II", "III"): (max(BOX["II"][1], BOX["III"][1]) + min(BOX["II"][3], BOX["III"][3])) / 2}
for (a, b), y in Y_ACROSS.items():
    assert max(BOX[a][1], BOX[b][1]) + 0.15 < y < min(BOX[a][3], BOX[b][3]) - 0.15, (a, b)

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I, "
       "shaded, is on the left and Part II is in the middle. Part III is on the right at the top, with Part IV "
       "below it. Arrows go from Part I to Part II, from Part II to Part III, and down from Part III to Part IV.")


@figure("p1-front-chapter-graph", size=(FULL, 1.6), alt=ALT)
def chapter_graph(c):
    for p, (name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, line_y(p, i)), ch, pos="right")
    gap = 0.08
    for a, b in ARROWS:
        if (a, b) in Y_ACROSS:
            y = Y_ACROSS[(a, b)]
            c.arrow((BOX[a][2] + gap, y), (BOX[b][0] - gap, y), width=0.6)
        else:
            x = X["III"] + W["III"] / 2
            c.arrow((x, BOX["III"][1] - gap), (x, BOX["IV"][3] + gap), width=0.6)
