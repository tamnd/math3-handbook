"""N2, front matter, fig:n2-chapter-graph. The four parts of N2, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other three parts. Every part after Part I is used by
Part IV, so Part IV sits as a band over Parts II and III. An arrow between two parts above Part I says that a chapter
of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below: it draws an arrow for every use between two parts above Part I, checks that every part uses
Part I, and checks that the arrows form no cycle.

The list comes from the Prerequisites sections of the chapter indexes, with one exception. The index of Chapter 16
has no Prerequisites section, so its list holds the chapters of this book that the files of Chapter 16 refer to.
Part III uses Part II because Chapter 11 uses the Jacobian matrix of Chapter 4 and the chain rule of Chapter 5, and its
proof of the change of variables theorem uses the inverse function theorem of Chapter 8. Part III uses Part I because Chapter 10 uses the compact sets of Chapter 2.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  The space $\\mathbb{R}^n$", ["1 The space $\\mathbb{R}^n$", "2 Open sets, limits and continuity",
                                               "3 Curves"]),
    "II": ("Part II  Differential calculus", ["4 Partial derivatives and the total derivative", "5 The chain rule",
                                              "6 Higher derivatives and Taylor's formula", "7 Extrema",
                                              "8 The inverse and implicit function theorems",
                                              "9 Lagrange multipliers"]),
    "III": ("Part III  Integral calculus", ["10 Multiple integrals", "11 Change of variables"]),
    "IV": ("Part IV  Vector calculus", ["12 Line integrals and vector fields", "13 Green's theorem",
                                        "14 Surfaces and surface integrals", "15 The theorems of Stokes and Gauss",
                                        "16 A first look at differential forms"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
assert sorted(PART_OF) == list(range(1, 17))
# The chapters that each chapter uses (the "Prerequisites" of its index; for Chapter 16, the references of its files).
USES = {2: [1], 3: [1, 2], 4: [1, 2], 5: [1, 2, 4], 6: [4, 5], 7: [2, 4, 6], 8: [1, 2, 4, 5], 9: [2, 4, 5, 7, 8],
        10: [2], 11: [4, 5, 8, 10], 12: [2, 3, 4, 5, 6], 13: [4, 10, 12], 14: [3, 4, 5, 10, 11, 12],
        15: [4, 5, 6, 10, 12, 13, 14], 16: [4, 5, 6, 10, 11, 12, 13, 14, 15]}
assert all(u < c for c, us in USES.items() for u in us)   # a chapter uses only chapters before it
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV"}   # every part uses Part I
ARROWS = [(a, b) for a, b in ALL if a != "I"]
# Each part above Part I uses every part above Part I before it.
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("III", "IV")])
ORDER = ["I", "II", "III", "IV"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

LINE, TOP, BAND = 0.5, 0.62, 1.15
FULL_W, W_II, X_III = 16.3, 9.5, 10.4   # Part II is wider than Part III, for the long titles of Chapters 4 and 8
MID = TOP + LINE * 6 + 0.2   # the height of the boxes of Parts II and III, for the six chapters of Part II
BOX = {
    "I": (0.0, 0.0, FULL_W, BAND),
    "II": (0.0, 1.55, W_II, 1.55 + MID),
    "III": (X_III, 1.55, FULL_W, 1.55 + MID),
}
BOX["IV"] = (0.0, BOX["II"][3] + 1.0, FULL_W, BOX["II"][3] + 1.0 + TOP + LINE * 3 + 0.2)
X_BAND_I = [0.2, 3.6, X_III + 0.2 - BOX["I"][0]]   # where the chapters of Part I start; the third lines up with Part III
X_COL_IV = [0.2, 8.9]   # the two columns of Part IV: Chapters 12 to 14, then Chapters 15 and 16
ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom. Above it, Part II is on the left and Part III on the right, with an arrow from "
       "Part II to Part III. Part IV is a wide band along the top, and arrows go straight up to it from Part II and "
       "from Part III.")


@figure("n2-front-chapter-graph", size=(FULL, 3.0), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["I"][1]):
        c.text((x0 + X_BAND_I[i], y0 + 0.3), ch, pos="right")
    x0, y0, x1, y1 = BOX["IV"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["IV"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["IV"][1]):
        col, row = divmod(i, 3)
        c.text((x0 + X_COL_IV[col], y1 - TOP - LINE * row - 0.15), ch, pos="right")
    for p in ("II", "III"):
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    y = (BOX["II"][1] + BOX["II"][3]) / 2   # across, at the middle of the boxes
    c.arrow((BOX["II"][2] + gap, y), (BOX["III"][0] - gap, y), width=0.6)
    for p in ("II", "III"):   # straight up, from the middle of the box to the band of Part IV
        x = (BOX[p][0] + BOX[p][2]) / 2
        c.arrow((x, BOX[p][3] + gap), (x, BOX["IV"][1] - gap), width=0.6)
