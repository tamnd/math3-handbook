"""D11, front matter, fig:d11-chapter-graph. The four parts of D11, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that the second part uses the first. The program checks the arrows against the
list of chapter prerequisites below: there is an arrow from part P to part Q exactly when a chapter of Q uses a chapter
of P, and the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I. Ways to think", ["1 How to attack a problem", "2 Invariants", "3 Monovariants",
                                    "4 The extremal principle"]),
    "II": ("Part II. Counting arguments", ["5 Pigeonhole arguments", "6 Double counting", "7 Bijections"]),
    "III": ("Part III. Structures", ["8 Colouring and tiling", "9 Graphs", "10 Combinatorial geometry"]),
    "IV": ("Part IV. Building and playing", ["11 Constructions", "12 Games"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index), apart from Chapter 1, which all use.
USES = {3: [2], 6: [5], 7: [6], 8: [2], 9: [4, 6], 10: [4, 5], 11: [3, 4], 12: [2, 3]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
                | {("I", PART_OF[c]) for c in range(2, 13) if PART_OF[c] != "I"})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("I", "IV"), ("II", "III")])
ORDER = ["I", "II", "III", "IV"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ARROWS)   # no cycle: every arrow goes forward

W, LINE, TOP = 5.6, 0.5, 0.62
HTOP = TOP + LINE * 4 + 0.2                 # the top row is as high as Part I, the bottom row as Part III
HBOT = TOP + LINE * 3 + 0.2
COLX = {"I": 0.0, "IV": 0.0, "II": 7.6, "III": 7.6}
ROWY = {"I": HBOT + 1.2, "II": HBOT + 1.2, "IV": 0.0, "III": 0.0}
BOX = {p: (COLX[p], ROWY[p], COLX[p] + W, ROWY[p] + (HTOP if p in ("I", "II") else HBOT)) for p in PARTS}

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is "
       "at the top left and Part II at the top right. Part IV is below Part I and Part III is below Part II. Arrows go "
       "from Part I to Parts II, III and IV, and from Part II to Part III.")


@figure("d11-front-chapter-graph", size=(FULL, 2.8), alt=ALT)
def chapter_graph(c):
    for p, (name, chapters) in PARTS.items():
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if p == "I" else "ink", width=0.6,
                       fill=tint("accent", 0.88) if p == "I" else "white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    g = 0.1
    xI0, yI0, xI1, yI1 = BOX["I"]
    xII0, yII0, xII1, yII1 = BOX["II"]
    mid = (yI0 + yI1) / 2
    c.arrow((xI1 + g, mid), (xII0 - g, mid), width=0.6)                               # I to II
    c.arrow(((xI0 + xI1) / 2, yI0 - g), ((xI0 + xI1) / 2, BOX["IV"][3] + g), width=0.6)  # I to IV
    c.arrow(((xII0 + xII1) / 2, yII0 - g), ((xII0 + xII1) / 2, BOX["III"][3] + g), width=0.6)  # II to III
    c.arrow((xI1 + g, yI0 + 0.3), (BOX["III"][0] - g, BOX["III"][3] - 0.3), width=0.6)  # I to III
