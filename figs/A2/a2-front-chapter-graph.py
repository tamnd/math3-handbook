"""A2, front matter, fig:a2-chapter-graph. The five parts of A2, the chapters in each, and the arrows between the parts.

An arrow from one part to another says that the second part uses the first. The program checks the arrows against the
list of chapter prerequisites below: there is an arrow from part P to part Q exactly when a chapter of Q uses a chapter
of P, and the arrows form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I", ["1 Vector spaces", "2 Quotients", "3 Duality", "4 Invariant subspaces"]),
    "II": ("Part II", ["5 Polynomials of operators", "6 The Jordan form", "7 The rational form"]),
    "III": ("Part III", ["8 Complex inner products", "9 The spectral theorem", "10 Forms"]),
    "IV": ("Part IV", ["11 Tensor products", "12 Exterior algebra"]),
    "V": ("Part V", ["13 Matrix analysis", "14 Numerical methods"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index), apart from the chapter before it.
USES = {2: [1], 3: [1, 2], 4: [1, 2], 5: [4], 6: [5], 7: [2, 5, 6], 8: [3, 4], 9: [4, 5, 8], 10: [3, 9],
        11: [1, 3], 12: [11], 13: [6, 9, 10], 14: [13]}
ARROWS = sorted({(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]})
assert ARROWS == sorted([("I", "II"), ("I", "III"), ("I", "IV"), ("II", "III"), ("II", "V"), ("III", "V")])
ORDER = ["I", "II", "III", "IV", "V"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in ARROWS)   # no cycle: every arrow goes forward

W, LINE, TOP = 4.7, 0.5, 0.62
X = {"I": 0.0, "II": 5.6, "III": 5.6, "IV": 5.6, "V": 11.2}
Y0 = {"II": 5.4, "III": 2.75, "IV": 0.45}           # bottom edges in the middle column


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


Y0["I"] = 2.75 + height("III") / 2 - height("I") / 2 + 0.7
Y0["V"] = 2.75 + height("III") / 2 - height("V") / 2
BOX = {p: (X[p], Y0[p], X[p] + W, Y0[p] + height(p)) for p in PARTS}

ALT = ("Five rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is "
       "on the left, Parts II, III and IV are in a column in the middle, and Part V is on the right. Arrows go from "
       "Part I to Parts II, III and IV, from Part II to Parts III and V, and from Part III to Part V.")


def edge(p, side):
    x0, y0, x1, y1 = BOX[p]
    return {"r": (x1, (y0 + y1) / 2), "l": (x0, (y0 + y1) / 2), "t": ((x0 + x1) / 2, y1),
            "b": ((x0 + x1) / 2, y0)}[side]


@figure("a2-front-chapter-graph", size=(FULL, 2.9), alt=ALT)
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
        if (a, b) == ("II", "III"):
            p, q = edge(a, "b"), edge(b, "t")
            c.arrow((p[0], p[1] - gap), (q[0], q[1] + gap), width=0.6)
            continue
        p, q = edge(a, "r"), edge(b, "l")
        c.arrow((p[0] + gap, p[1]), (q[0] - gap, q[1]), width=0.6)
