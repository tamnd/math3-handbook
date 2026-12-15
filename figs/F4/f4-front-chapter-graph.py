"""F4, front matter, fig:f4-chapter-graph. The four parts of F4, the chapters in each, and the arrows between the parts.

The program derives the arrows from the list of chapter prerequisites below. A part uses another part when one of its
chapters uses a chapter of the other. The figure draws only the arrows that no path of other arrows gives (the
transitive reduction), and the program checks that every arrow goes forward, so that the parts form no cycle.
"""

from mhb.figlib import FULL, figure, tint

PARTS = {
    "I": ("Part I The language", ["1 Lean and the editor", "2 Terms and types", "3 Tactic and term proofs",
                                  "4 Structures and classes"]),
    "II": ("Part II The library", ["5 The layout of Mathlib", "6 Finding lemmas", "7 Automation",
                                   "8 Sets, functions, quotients"]),
    "III": ("Part III A chapter in Lean", ["9 Linear maps in Lean"]),
    "IV": ("Part IV Large projects", ["10 Large projects", "11 How math3-lean works"]),
}
PART_OF = {n: p for p, (_, chs) in PARTS.items() for n in (int(c.split()[0]) for c in chs)}
# The chapters that each chapter uses (the "Prerequisites" of its index).
USES = {2: [1], 3: [1, 2], 4: [2, 3], 5: [4], 6: [3, 5], 7: [3, 6], 8: [2, 4], 9: [4, 7, 8], 10: [5, 6],
        11: [3, 5, 10]}
ORDER = ["I", "II", "III", "IV"]
USED = {(PART_OF[u], PART_OF[c]) for c, us in USES.items() for u in us if PART_OF[u] != PART_OF[c]}
assert all(ORDER.index(a) < ORDER.index(b) for a, b in USED)   # no cycle: every arrow goes forward


def reaches(a, b, skip):
    """Is there a path from part a to part b in USED that does not use the arrow skip?"""
    todo, seen = [a], {a}
    while todo:
        x = todo.pop()
        for p, q in USED:
            if p == x and (p, q) != skip and q not in seen:
                if q == b:
                    return True
                seen.add(q)
                todo.append(q)
    return False


ARROWS = sorted(e for e in USED if not reaches(e[0], e[1], e))
assert ARROWS == [("I", "II"), ("II", "III"), ("II", "IV")]

W, LINE, TOP = 6.2, 0.5, 0.62
X = {"I": 0.0, "II": 7.2, "III": 14.4, "IV": 14.4}


def height(p):
    return TOP + LINE * len(PARTS[p][1]) + 0.2


MID = height("II") / 2
Y0 = {"I": 0.0, "II": 0.0, "III": MID + 0.25, "IV": MID - 0.25 - height("IV")}
BOX = {p: (X[p], Y0[p], X[p] + W, Y0[p] + height(p)) for p in PARTS}

ALT = ("Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. Part I is "
       "on the left, Part II is in the middle, and Parts III and IV are on the right, one above the other. Arrows go "
       "from Part I to Part II, and from Part II to Parts III and IV.")


@figure("f4-front-chapter-graph", size=(FULL, 2.3), alt=ALT)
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
        x0, y0, x1, y1 = BOX[a]
        u0, v0, u1, v1 = BOX[b]
        p = (x1 + gap, (y0 + y1) / 2)
        q = (u0 - gap, (v0 + v1) / 2)
        c.arrow(p, q, width=0.6)
