"""A4, front matter, fig:a4-chapter-graph. The four parts of A4, the chapters in each, and the arrows between the parts.

Every part uses Part I, so Part I sits as a band under the other three parts. An arrow between two upper parts says that
a chapter of the second part uses a chapter of the first. The program checks the arrows against the list of chapter
prerequisites below, and checks that every part uses Part I and that the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I  Rings and ideals", ["1 Rings and ideals", "2 Quotient rings", "3 Domains and fractions"]),
    "II": ("Part II  Factorization", ["4 PIDs and UFDs", "5 Polynomial rings", "6 Irreducibility",
                                      "7 Chinese remainders"]),
    "III": ("Part III  Modules", ["8 Modules", "9 Modules over a PID", "10 Canonical forms"]),
    "IV": ("Part IV  Chain conditions", ["11 Noetherian rings"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [2, 3], 5: [3, 4], 6: [4, 5], 7: [2, 4], 8: [1, 2], 9: [4, 7, 8], 10: [5, 9],
        11: [2, 4, 8]}
ALL = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert {b for a, b in ALL if a == "I"} == {"II", "III", "IV"}   # every part uses Part I
ARROWS = [(a, b) for a, b in ALL if a != "I"]
assert sorted(ARROWS) == sorted([("II", "III"), ("II", "IV"), ("III", "IV")])
ORDER = ["I", "II", "III", "IV"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ALL)   # no cycle: every arrow goes forward

W, LINE, TOP = 4.9, 0.5, 0.62
X = {"II": 0.0, "III": 5.7, "IV": 11.4}
Y0 = 1.55


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


BOX = {p: (X[p], Y0, X[p] + W, Y0 + height(p)) for p in X}
BOX["I"] = (0.0, 0.0, 16.3, 1.15)

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is a "
       "wide band along the bottom, under the other three parts. Above it, Part II is on the left, Part III in the "
       "middle and Part IV on the right. Arrows go from Part II to Part III and from Part III to Part IV, and a "
       "third arrow goes from the top of Part II over Part III into the top of Part IV.")


@figure("a4-front-chapter-graph", size=(FULL, 2.4), alt=ALT)
def chapter_graph(c):
    x0, y0, x1, y1 = BOX["I"]
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((x0 + 0.2, y1 - 0.3), PARTS["I"][0], pos="right", color="accent")
    for i, ch in enumerate(PARTS["I"][1]):
        c.text((x0 + 0.2 + 5.4 * i, y0 + 0.3), ch, pos="right")
    for p in X:
        name, chapters = PARTS[p]
        x0, y0, x1, y1 = BOX[p]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=0.6, fill="white")
        c.text((x0 + 0.2, y1 - 0.3), name, pos="right", color="accent")
        for i, ch in enumerate(chapters):
            c.text((x0 + 0.2, y1 - TOP - LINE * i - 0.15), ch, pos="right")
    gap = 0.08
    y = Y0 + 0.55   # low enough to sit inside all three boxes
    for a, b in [("II", "III"), ("III", "IV")]:
        c.arrow((BOX[a][2] + gap, y), (BOX[b][0] - gap, y), width=0.6)
    # Part II to Part IV: up from the top of Part II, over Part III, down into the top of Part IV
    top = BOX["II"][3] + 0.3
    xa = (BOX["II"][0] + BOX["II"][2]) / 2
    xb = (BOX["IV"][0] + BOX["IV"][2]) / 2
    c.polyline([(xa, BOX["II"][3] + gap), (xa, top), (xb, top)], width=0.6)
    c.arrow((xb, top), (xb, BOX["IV"][3] + gap), width=0.6)
