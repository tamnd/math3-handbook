"""N1, front matter, fig:n1-chapter-graph. The five parts of N1, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that the second part uses the first. The program finds the uses of one part by
another from the list of chapter prerequisites below. All uses but one go forward, and their transitive reduction is
the chain I, II, III, IV, V. The one use that goes back is drawn dashed: Chapter 12 uses the sine, the cosine and the
number pi of Chapter 16. The program checks that Chapter 16 uses neither Chapter 12 nor Chapter 13, so the chapters
still form no cycle, and that the drawn arrows give back every use by chains.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", ["1 The real numbers", "2 Sequences and limits", "3 Completeness at work", "4 Series of numbers",
                     "5 Limits and continuity", "6 Functions on intervals"]),
    "II": ("Part II", ["7 The derivative", "8 Mean value theorem", "9 Taylor's theorem"]),
    "III": ("Part III", ["10 The Riemann integral", "11 Fundamental theorem", "12 Integration techniques",
                         "13 Numerical methods"]),
    "IV": ("Part IV", ["14 Series of functions", "15 Power series", "16 Elementary functions"]),
    "V": ("Part V", ["17 Differential equations"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index). A chapter that names Chapter 16 only for an
# example is not counted; Chapter 12 is, because Sections 12.3, 12.6 and 12.7 need the sine, the cosine and pi.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2], 6: [1, 2, 3, 5], 7: [1, 5, 6], 8: [2, 5, 6, 7], 9: [3, 7, 8],
        10: [1, 5, 6], 11: [7, 8, 10], 12: [5, 8, 10, 11, 16], 13: [3, 6, 7, 8, 9, 10, 11],
        14: [2, 3, 4, 5, 6, 7, 10, 11], 15: [2, 3, 4, 7, 8, 9, 11, 14], 16: [3, 4, 6, 7, 8, 11, 15],
        17: [7, 8, 9, 10, 11, 14, 16]}
# No cycle among the chapters: each chapter uses only chapters that come before it, apart from 12 using 16.
BACK = {(u, c) for c, us in USES.items() for u in us if u > c}
assert BACK == {(16, 12)}
REACH_CH = {(u, c) for c, us in USES.items() for u in us}
for _ in USES:
    REACH_CH |= {(a, d) for a, b in REACH_CH for e, d in REACH_CH if b == e}
assert all(a != b for a, b in REACH_CH)
assert (12, 16) not in REACH_CH and (13, 16) not in REACH_CH
ORDER = ["I", "II", "III", "IV", "V"]
USED = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
FORWARD = {(a, b) for a, b in USED if ORDER.index(a) < ORDER.index(b)}
assert USED - FORWARD == {("IV", "III")}
assert FORWARD == {("I", "II"), ("I", "III"), ("I", "IV"), ("II", "III"), ("II", "IV"), ("II", "V"), ("III", "IV"),
                   ("III", "V"), ("IV", "V")}
ARROWS = sorted((a, b) for a, b in FORWARD if not any((a, m) in FORWARD and (m, b) in FORWARD for m in ORDER))
assert ARROWS == [("I", "II"), ("II", "III"), ("III", "IV"), ("IV", "V")]
# Every forward use is an arrow or a chain of arrows, so the picture loses nothing.
REACH = set(ARROWS)
for _ in ORDER:
    REACH |= {(a, d) for a, b in REACH for c, d in REACH if b == c}
assert FORWARD <= REACH

LINE, TOP, GAP = 0.5, 0.62, 0.7
# The middle column is wider, for the long titles of Chapters 8 and 12 in the Vietnamese labels.
W = {"I": 4.7, "II": 5.4, "III": 5.4, "IV": 4.7, "V": 4.7}
X = {"I": 0.0, "II": 5.6, "III": 5.6, "IV": 11.9, "V": 11.9}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


def line_y(p, i):
    """The height of the i-th chapter line of part p."""
    return Y0[p] + height(p) - TOP - LINE * i - 0.15


Y0 = {"III": 0.0}
Y0["II"] = height("III") + GAP
TOTAL = Y0["II"] + height("II")
Y0["I"] = TOTAL / 2 - height("I") / 2
# Part IV has its top at the top of Part III, so that the lines of Chapters 12 and 16 are at one height.
Y0["IV"] = height("III") - height("IV")
Y0["V"] = height("III") + GAP
BOX = {p: (X[p], Y0[p], X[p] + W[p], Y0[p] + height(p)) for p in PARTS}
assert abs(line_y("III", 2) - line_y("IV", 2)) < 1e-9
Y_ACROSS = {("I", "II"): (max(BOX["I"][1], BOX["II"][1]) + min(BOX["I"][3], BOX["II"][3])) / 2,
            ("III", "IV"): line_y("III", 0)}
for (a, b), y in Y_ACROSS.items():
    assert max(BOX[a][1], BOX[b][1]) + 0.15 < y < min(BOX[a][3], BOX[b][3]) - 0.15, (a, b)

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is on "
       "the left. Part II is in the middle at the top, with Part III below it. Part V is on the right at the top, "
       "with Part IV below it. Solid arrows go from Part I to Part II, down from Part II to Part III, from Part III "
       "to Part IV, and up from Part IV to Part V. A dashed arrow goes back from the line of Chapter 16 in Part IV "
       "to the line of Chapter 12 in Part III.")


@figure("n1-front-chapter-graph", size=(FULL, 2.0), alt=ALT)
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
        elif (a, b) == ("II", "III"):
            x = X["II"] + W["II"] / 2
            c.arrow((x, BOX["II"][1] - gap), (x, BOX["III"][3] + gap), width=0.6)
        else:
            x = X["IV"] + W["IV"] / 2
            c.arrow((x, BOX["IV"][3] + gap), (x, BOX["V"][1] - gap), width=0.6)
    y = line_y("IV", 2)
    c.arrow((BOX["IV"][0] - gap, y), (BOX["III"][2] + gap, y), width=0.6, dash="dashed")
