"""P2, front matter, fig:p2-chapter-graph. The four parts of P2, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other three parts. An arrow between two upper parts says that
a chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below, and checks that every part uses Part I and that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Samples", ["1 Descriptive statistics", "2 Sampling distributions"]),
    "II": ("Part II  Estimation", ["3 Point estimation", "4 Maximum likelihood", "5 Confidence intervals"]),
    "III": ("Part III  Inference", ["6 Hypothesis tests", "7 Bayesian inference", "8 Rank tests",
                                    "9 The bootstrap"]),
    "IV": ("Part IV  Linear models", ["10 Least squares", "11 Analysis of variance",
                                      "12 Normal linear model"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
assert sorted(PART_OF) == list(range(1, 13))
# The chapters that each chapter uses (the "Prerequisites" of its index), as in docs/plan/24_p2.md.
USES = {2: [1], 3: [1, 2], 4: [2, 3], 5: [2, 4], 6: [2, 4, 5], 7: [3, 4, 5], 8: [1, 6], 9: [1, 3, 5],
        10: [2, 5, 6], 11: [2, 6, 8, 10], 12: [2, 4, 6, 10, 11]}
assert all(u < c for c, us in USES.items() for u in us)   # each chapter uses earlier chapters only
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV"}   # every part uses Part I
ARROWS = [(a, b) for a, b in ALL if a != "I"]
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("III", "IV")])
ORDER = ["I", "II", "III", "IV"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

LINE, TOP = 0.5, 0.62
W = {"II": 4.6, "III": 5.0, "IV": 5.6}   # Part IV is widest: its Vietnamese names are the longest
X = {"II": 0.0, "III": 5.25, "IV": 10.9}
Y0 = 1.55


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


BOX = {p: (X[p], Y0, X[p] + W[p], Y0 + height(p)) for p in X}
BOX["I"] = (0.0, 0.0, 16.5, 1.15)

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and short titles of its chapters. Part I, "
       "Samples, is a wide band along the bottom, under the other three parts. Above it, Part II, Estimation, is on "
       "the left, Part III, Inference, in the middle and Part IV, Linear models, on the right. Arrows go from Part II "
       "to Part III and from Part III to Part IV, and a third arrow goes from the top of Part II over Part III into "
       "the top of Part IV.")


@figure("p2-front-chapter-graph", size=(FULL, 2.4), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["I"][1]):
        c.text((x0 + 0.2 + 5.7 * i, y0 + 0.3), ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    y = Y0 + 0.55   # low enough to sit inside the height of all three boxes
    for a, b in [("II", "III"), ("III", "IV")]:
        c.arrow((BOX[a][2] + gap, y), (BOX[b][0] - gap, y), width=0.6)
    # Part II to Part IV: up from the top of Part II, over Part III, down into the top of Part IV
    top = max(BOX[p][3] for p in X) + 0.3
    xa = (BOX["II"][0] + BOX["II"][2]) / 2
    xb = (BOX["IV"][0] + BOX["IV"][2]) / 2
    c.polyline([(xa, BOX["II"][3] + gap), (xa, top), (xb, top)], width=0.6)
    c.arrow((xb, top), (xb, BOX["IV"][3] + gap), width=0.6)
