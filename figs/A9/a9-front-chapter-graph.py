"""A9, front matter, fig:a9-chapter-graph. The twelve chapters of A9 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the list of chapter uses below. It draws an arrow only when no path of other arrows already gives it, checks that
the uses form no cycle, and checks that each reading path of the front matter holds every chapter that it uses.
Sections 10.1 to 10.5 are read without the rest of Chapter 10 on one path, so the program checks the paths with these
sections as a separate unit. It also checks that no arrow crosses a box.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Lie algebras", 2: r"2 Modules of $\mathfrak{sl}_2$", 3: "3 Solvable", 4: "4 Killing form",
          5: "5 Weyl's theorem", 6: "6 Root spaces", 7: "7 Root systems", 8: "8 Weyl group",
          9: "9 Classification", 10: "10 PBW", 11: "11 Highest weight", 12: "12 Characters"}
PART = {1: "I", 2: "I", 3: "II", 4: "II", 5: "II", 6: "III", 7: "III", 8: "III", 9: "IV", 10: "V", 11: "V",
        12: "V"}
# The units that each unit uses, from the chapter entries of docs/plan/49_a9.md, Sections 3 and 5. "10a" is Sections
# 10.1 to 10.5 (the enveloping algebra, the PBW theorem and computing in U), and "10" is the rest of Chapter 10.
# Section 10.7 names the Serre relations of Chapter 9 as a pointer forward; that is not counted as a use.
# In the same way Section 9.7 points forward to the free Lie algebra of Section 10.6, and that is not a use either.
USES = {1: [], 2: [1], 3: [1], 4: [1, 3], 5: [2, 4], 6: [2, 5], 7: [6], 8: [7], 9: [6, 7, 8], "10a": [1, 2],
        10: ["10a"], 11: [2, 6, 7, 8, 10], 12: [2, 5, 8, 10, 11]}
CHAPTER = {u: int(str(u).rstrip("a")) for u in USES}


def closure(units):
    """The units together with every unit that they use, directly or through others."""
    out, todo = set(units), list(units)
    while todo:
        for u in USES[todo.pop()]:
            if u not in out:
                out.add(u)
                todo.append(u)
    return out


def chapters(*cs):
    """The units of whole chapters."""
    return {u for u in USES if CHAPTER[u] in cs}


# No cycle: every use points back to a unit of an earlier chapter, or from the rest of Chapter 10 to its start.
assert all(CHAPTER[u] < CHAPTER[c] or (u, c) == ("10a", 10) for c, us in USES.items() for u in us)
# The reading paths of the front matter contain every unit that they use.
CORE = chapters(*range(1, 7))
PATHS = {"core": CORE, "milestone, A11, A19": CORE | chapters(7, 8, 9), "G12": CORE | chapters(7, 8, 9, 10, 11, 12),
         "A20, F25, A28, C14": chapters(*range(1, 13)), "sl2 first": chapters(1, 2) | {"10a"},
         "one semester": chapters(*range(1, 8))}
assert all(closure(p) == p for p in PATHS.values())

# The arrows between chapters: the uses of whole chapters, without those that a path of other uses gives.
EDGES = {(CHAPTER[u], CHAPTER[c]) for c, us in USES.items() for u in us if CHAPTER[u] != CHAPTER[c]}


def reaches(edges, a, b):
    """Whether a path of the given edges leads from a to b."""
    seen, todo = set(), [a]
    while todo:
        x = todo.pop()
        for u, v in edges:
            if u == x and v not in seen:
                seen.add(v)
                todo.append(v)
    return b in seen


ARROWS = sorted(e for e in EDGES if not reaches(EDGES - {e}, *e))
assert ARROWS == [(1, 2), (1, 3), (2, 5), (2, 10), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (8, 11),
                  (10, 11), (11, 12)]
assert all(reaches(ARROWS, a, b) for a, b in EDGES)   # every use is shown by a path of arrows

# The layout, in centimeters: four rows and five columns. Part II runs along the top row and down to Chapter 5,
# Part III goes on to the right, and Chapters 9, 11 and 12 form the bottom row. The boxes of a row do not overlap,
# each box is wide enough for its title, and every arrow goes down, or right along a row to the next box.
CELL = {1: (0, 0), 3: (0, 1), 4: (0, 2), 2: (1, 0), 5: (1, 2), 6: (1, 3), 7: (1, 4), 10: (2, 1), 8: (2, 4),
        11: (3, 2), 12: (3, 3), 9: (3, 4)}
ROW = {c: r for c, (r, k) in CELL.items()}
# The columns with a gap of 0.25 between them. The second one holds short titles, and the fourth one is wider, because the
# Vietnamese title of Chapter 6 is 2.64 wide.
COLW = [2.55, 2.3, 2.55, 2.8, 2.55]
X = {c: 0.025 + sum(COLW[:k]) + 0.25 * k + COLW[k] / 2 for c, (r, k) in CELL.items()}
BW = {c: COLW[k] for c, (r, k) in CELL.items()}
BH, STEP = 0.84, 1.3
Y = {c: -STEP * ROW[c] for c in TITLES}
for r in range(4):
    row = sorted((X[c] - BW[c] / 2, X[c] + BW[c] / 2) for c in TITLES if ROW[c] == r)
    assert all(a[1] + 0.2 < b[0] for a, b in zip(row, row[1:]))
assert len(set(CELL.values())) == len(CELL) == len(TITLES)
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW[c] for c in TITLES)
assert all(ROW[a] < ROW[b] or (ROW[a] == ROW[b] and X[a] < X[b]) for a, b in ARROWS)
# An arrow along a row joins two boxes with no box between them.
assert all(not any(ROW[c] == ROW[a] and X[a] < X[c] < X[b] for c in TITLES) for a, b in ARROWS if ROW[a] == ROW[b])


def ends(a, b):
    """The ends of the arrow from box a to box b: right side to left side along a row, else bottom to top. A slanted
    arrow leaves and enters 0.4 cm off the middle of the box, toward the other box, so that the two arrows into
    Chapter 11 do not meet."""
    if ROW[a] == ROW[b]:
        return (X[a] + BW[a] / 2 + 0.05, Y[a]), (X[b] - BW[b] / 2 - 0.05, Y[b])
    d = 0.0 if X[a] == X[b] else (0.4 if X[b] > X[a] else -0.4)
    return (X[a] + d, Y[a] - BH / 2 - 0.05), (X[b] - d, Y[b] + BH / 2 + 0.05)


# No arrow passes through a box other than its two ends, with a margin of 0.1 cm.
for a, b in ARROWS:
    (px, py), (qx, qy) = ends(a, b)
    for k in range(201):
        t = k / 200
        x, y = px + t * (qx - px), py + t * (qy - py)
        for c in TITLES:
            if c not in (a, b):
                assert not (abs(x - X[c]) < BW[c] / 2 + 0.1 and abs(y - Y[c]) < BH / 2 + 0.1), (a, b, c)

COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4", "V": "series5"}

ALT = ("Twelve boxes, one for each chapter, in four rows. The top row holds Chapters 1, 3 and 4, with arrows from 1 "
       "to 3 and from 3 to 4. Chapter 1 has an arrow down to Chapter 2, and Chapter 4 an arrow down to Chapter 5. In "
       "the second row, Chapter 2 has an arrow right to Chapter 5, and arrows go on from 5 to 6 and from 6 to 7. "
       "Chapter 2 also has an arrow down to Chapter 10, and Chapter 7 an arrow down to Chapter 8. In the bottom row, "
       "Chapter 11 has arrows from Chapters 10 and 8 and an arrow right to Chapter 12, and Chapter 9 has an arrow "
       "from Chapter 8. Each box names its part on a second line, and the boxes of each part share a color.")


@figure("a9-front-chapter-graph", size=(FULL, 2.2), alt=ALT)
def chapter_graph(c):
    for ch, title in TITLES.items():
        x, y, w, col = X[ch], Y[ch], BW[ch], COLOR[PART[ch]]
        c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.12, color=col, width=0.6,
                       fill=tint(col, 0.88))
        c.text((x, y + 0.19), title, size="footnotesize")
        c.text((x, y - 0.19), f"Part {PART[ch]}", size="footnotesize", color="muted")
    for a, b in ARROWS:
        p, q = ends(a, b)
        c.arrow(p, q, width=0.6)
