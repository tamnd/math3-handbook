"""F1, front matter, fig:f1-chapter-graph. The four parts of F1, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other three parts. Every part after Part I is used by
Part IV, so Part IV sits as a band over Parts II and III. An arrow between two parts above Part I says that a chapter
of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below: it draws an arrow for every use between two parts above Part I, checks that every part uses
Part I, and checks that the arrows form no cycle.

The parts are blocks of chapters in order. A plan that put Chapter 11 with the numbers of Part III would make a cycle,
since Chapter 11 uses the pigeonhole principle of Chapter 10, and Chapter 10 uses Chapters 7 and 9. The list keeps
two uses that the Prerequisites sections name for a small part of a chapter only: Chapter 8 uses the Hasse diagrams of
Chapter 6 for one figure and some exercises, and Section 10.4 uses the primes of Sections 9.2 and 9.3. Neither changes
an arrow, since Chapter 7 uses Chapters 4 and 5 and Chapter 9 uses Chapter 6, and Chapter 10 uses Chapter 7.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Logic and proof", ["1 Statements and connectives", "2 Quantifiers", "3 Proofs"]),
    "II": ("Part II  Sets, functions and relations", ["4 Sets", "5 Functions", "6 Relations, equivalence and order"]),
    "III": ("Part III  Numbers", ["7 Induction and recursion", "8 The integers and division",
                                  "9 Primes and congruences"]),
    "IV": ("Part IV  Infinity, number systems and practice", ["10 Cardinality", "11 From ℕ to ℚ",
                                                              "12 Reading and writing proofs"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
assert sorted(PART_OF) == list(range(1, 13))
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [1, 2, 3, 4, 5], 7: [1, 2, 3, 4, 5],
        8: [1, 2, 3, 6, 7], 9: [6, 7, 8], 10: [4, 5, 6, 7, 9], 11: [3, 6, 7, 8, 10], 12: [1, 2, 3, 4, 5, 7, 8, 11]}
assert all(u < c for c, us in USES.items() for u in us)   # a chapter uses only chapters before it
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV"}   # every part uses Part I
ARROWS = [(a, b) for a, b in ALL if a != "I"]
# Each part above Part I uses every part above Part I before it.
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("III", "IV")])
ORDER = ["I", "II", "III", "IV"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

W, LINE, TOP, BAND = 7.7, 0.5, 0.62, 1.15
FULL_W = 2 * W + 0.9
MID = TOP + LINE * 3 + 0.2   # the height of the boxes of Parts II and III
BOX = {
    "I": (0.0, 0.0, FULL_W, BAND),
    "II": (0.0, 1.55, W, 1.55 + MID),
    "III": (W + 0.9, 1.55, FULL_W, 1.55 + MID),
}
BOX["IV"] = (0.0, BOX["II"][3] + 1.0, FULL_W, BOX["II"][3] + 1.0 + BAND)
X_BAND = {"I": [0.2, 5.8, 8.8], "IV": [0.2, 5.0, 8.8]}   # where the chapters of a band start; the third lines up
# with Part III
ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom. Above it, Part II is on the left and Part III on the right, with an arrow from "
       "Part II to Part III. Part IV is a wide band along the top, and arrows go straight up to it from Part II and "
       "from Part III.")


@figure("f1-front-chapter-graph", size=(FULL, 2.85), alt=ALT)
def chapter_graph(c):
    for p in ("I", "IV"):
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
        c.text((x0 + 0.2, y1 - 0.3), PARTS[p][0], pos="right", color="accent")
        for i, ch in enumerate(PARTS[p][1]):
            c.text((x0 + X_BAND[p][i], y0 + 0.3), ch, pos="right")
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
