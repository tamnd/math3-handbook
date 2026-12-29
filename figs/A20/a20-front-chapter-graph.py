"""A20, front matter, fig:a20-chapter-graph. The twelve chapters of A20 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the chapter uses of docs/plan/101_a20.md, Section 4. It draws an arrow only when no path of other arrows already
gives it, and checks that the uses form no cycle. It then checks the section uses of the same place: each one is
shown by a path of arrows, and each reading path of the front matter holds every section that its sections use.
It also checks that no arrow crosses a box.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Cartan matrices", 2: "2 Generators", 3: "3 Invariant form", 4: "4 Weyl group",
          5: "5 Loop algebras", 6: "6 Integrable", 7: "7 Weyl-Kac", 8: "8 Macdonald", 9: "9 Virasoro",
          10: "10 Theta functions", 11: "11 Vertex operators", 12: "12 Moonshine"}
PART = {1: "I", 2: "I", 3: "I", 4: "I", 5: "II", 6: "II", 7: "III", 8: "III", 9: "III", 10: "III", 11: "IV",
        12: "IV"}
# The chapters whose proofs each chapter uses, from the table of the plan.
USES = {1: [], 2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3], 6: [2, 3, 4, 5], 7: [2, 3, 4, 6], 8: [1, 3, 4, 5, 7],
        9: [3, 5, 6, 8], 10: [4, 5, 6, 7, 8, 9], 11: [5, 6, 7, 8], 12: [2, 3]}
# The sections whose proofs and definitions each section uses, from the second table of the plan. Opening sections,
# closing sections and sections that only state have no line.
SECTION_USES = {
    "1.2": [], "1.3": ["1.2"], "1.4": ["1.2"], "1.5": ["1.3", "1.4"], "1.6": ["1.4", "1.5"], "1.7": ["1.6"],
    "1.8": ["1.5", "1.6"], "2.2": ["1.2"], "2.3": ["2.2"], "2.4": ["2.3"], "2.5": ["2.4"], "2.6": ["2.4"],
    "2.7": ["2.4", "2.6"], "3.2": ["1.3", "2.2"], "3.3": ["2.4", "3.2"], "3.4": ["2.4", "3.3"],
    "3.5": ["1.5", "1.7", "3.2"], "3.6": ["3.3", "3.4"], "3.7": ["3.6"], "4.2": ["2.4", "2.6"], "4.3": ["4.2"],
    "4.4": ["1.4", "4.2", "4.3"], "4.5": ["3.4", "4.2"], "4.6": ["1.4", "1.5", "2.4", "3.3", "4.2", "4.5"],
    "4.7": ["1.7", "3.5", "4.5", "4.6"], "4.8": ["3.5", "4.4", "4.7"], "5.2": [], "5.3": ["5.2"],
    "5.4": ["1.7", "2.5", "5.3"], "5.5": ["3.5", "5.4"], "5.6": ["3.5", "3.6", "5.5"], "5.7": ["2.5", "5.3"],
    "5.8": ["5.3"], "6.2": ["2.4"], "6.3": ["6.2"], "6.4": ["2.6", "4.2"], "6.5": ["2.6", "6.2", "6.4"],
    "6.6": ["1.4", "4.4", "5.6", "6.4", "6.5"], "6.7": ["3.7", "6.2", "6.5"], "6.8": ["3.6", "3.7", "6.5"],
    "7.2": ["4.2", "6.3"], "7.3": ["3.7", "6.3", "7.2"], "7.4": ["4.4", "6.4", "6.5", "7.2", "7.3"], "7.5": ["7.4"],
    "7.6": ["2.3", "2.6", "3.6", "4.2", "4.6", "6.2"], "7.7": ["6.4", "7.4"], "7.8": ["7.5"],
    "8.2": ["4.6", "4.7", "7.5"], "8.3": ["8.2"], "8.4": ["3.5", "4.8", "5.5", "5.6", "7.5"], "8.5": ["8.4"],
    "8.6": ["3.7", "8.5"], "8.7": ["5.7", "7.5", "7.8"], "9.2": ["5.2"], "9.3": ["9.2"], "9.4": ["9.2"],
    "9.5": ["3.7", "5.4", "9.2"], "9.6": ["5.6", "8.6", "9.5"], "9.7": ["6.7", "6.8", "9.3", "9.5", "9.6"],
    "10.2": [], "10.3": ["5.5", "6.3", "10.2"], "10.4": ["4.8", "7.4", "10.2"], "10.5": ["10.2", "10.4"],
    "10.6": ["7.4", "9.6", "10.3", "10.4", "10.5"], "10.7": ["6.6", "8.3", "10.6"], "11.2": [], "11.3": [],
    "11.4": ["11.2", "11.3"], "11.5": ["5.4", "5.6", "6.4", "7.4", "11.4"], "11.6": ["6.8", "11.3", "11.5"],
    "11.7": ["8.2", "11.4"], "11.8": ["11.2"], "12.2": ["2.3", "2.4", "3.3"], "12.3": ["12.2"], "12.5": []
}

assert all(u < c for c, us in USES.items() for u in us)       # no cycle
EDGES = {(u, c) for c, us in USES.items() for u in us}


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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 5), (3, 12), (4, 6), (5, 6), (6, 7), (7, 8), (8, 9), (8, 11),
                  (9, 10)]
assert all(reaches(ARROWS, a, b) for a, b in EDGES)


def chapter(s):
    """The chapter of a section number such as "4.6"."""
    return int(s.split(".")[0])


# Every use of a section of another chapter is shown by a path of arrows.
assert all(chapter(u) == chapter(s) or reaches(ARROWS, chapter(u), chapter(s))
           for s, us in SECTION_USES.items() for u in us)


def sections(c, a, b):
    """Sections c.a to c.b."""
    return {f"{c}.{k}" for k in range(a, b + 1)}


def whole(c):
    """The sections of chapter c that have a line in the table."""
    return {s for s in SECTION_USES if chapter(s) == c}


def closure(units):
    """The sections together with every section that they use, directly or through others."""
    out, todo = set(units), list(units)
    while todo:
        for u in SECTION_USES.get(todo.pop(), []):
            if u not in out:
                out.add(u)
                todo.append(u)
    return out


# The reading paths of the front matter, each closed under the uses.
MILESTONE = (sections(1, 2, 4) | sections(2, 2, 6) | sections(3, 2, 4) | sections(3, 6, 7) | sections(4, 2, 4)
             | sections(6, 2, 5) | sections(7, 2, 5))
IDENTITIES = MILESTONE | sections(1, 5, 7) | {"3.5"} | sections(4, 5, 8) | sections(5, 2, 6) | sections(8, 2, 5)
PATHS = {
    "milestone": MILESTONE,
    "identities": IDENTITIES,
    "Serre": sections(1, 2, 5) | sections(2, 2, 6) | sections(3, 2, 4) | sections(3, 6, 7) | {"4.2", "4.5", "4.6",
                                                                                                 "6.2", "7.6"},
    "affine": sections(1, 2, 7) | sections(2, 2, 6) | sections(3, 2, 6) | sections(4, 2, 8) | whole(5),
    "number theory": IDENTITIES | {"5.7", "6.6", "7.8", "8.6", "8.7", "9.2", "9.5", "9.6"} | whole(10),
    "physics": IDENTITIES | whole(6) | {"8.6"} | whole(9) | whole(11),
    "moonshine": IDENTITIES | sections(11, 2, 5) | whole(12),
    "Chapter 12 alone": sections(1, 2, 3) | sections(2, 2, 4) | sections(3, 2, 3) | whole(12),
    "one semester": (set().union(*(whole(c) for c in range(1, 8))) - {"1.8", "2.8", "4.9", "5.7", "6.8", "7.8"})
    | sections(8, 2, 6),
}
assert all(closure(p) == p for p in PATHS.values()), [k for k, p in PATHS.items() if closure(p) != p]

# The layout, in centimeters: four rows and five columns. Part I runs along the top row from Chapter 1 to Chapter 3,
# with Chapter 12 at its right, and Chapters 4 and 5 hang below Chapter 3. The row of Chapter 6 runs on to the
# right through Chapters 7, 8 and 9, and Chapters 11 and 10 hang below Chapters 8 and 9. Every arrow goes down, or
# right along a row to the next box.
CELL = {1: (0, 0), 2: (0, 1), 3: (0, 2), 12: (0, 3), 4: (1, 1), 5: (1, 2), 6: (2, 1), 7: (2, 2), 8: (2, 3),
        9: (2, 4), 11: (3, 3), 10: (3, 4)}
ROW = {c: r for c, (r, k) in CELL.items()}
COLW = [2.6, 2.2, 2.45, 2.9, 2.75]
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
assert all(not any(ROW[c] == ROW[a] and X[a] < X[c] < X[b] for c in TITLES) for a, b in ARROWS if ROW[a] == ROW[b])


def ends(a, b):
    """The ends of the arrow from box a to box b: right side to left side along a row, else bottom to top. A slanted
    arrow leaves and enters 0.4 cm off the middle of the box, toward the other box."""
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

COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4"}

ALT = ("Twelve boxes, one for each chapter, in four rows. The top row holds Chapters 1, 2, 3 and 12, with arrows "
       "from 1 to 2, from 2 to 3 and from 3 to 12. Chapter 3 has arrows down to Chapters 4 and 5 in the second row. "
       "Both have arrows down to Chapter 6 in the third row, which goes on to the right through Chapters 7, 8 and 9. "
       "Chapter 8 has an arrow down to Chapter 11, and Chapter 9 an arrow down to Chapter 10, in the bottom row. "
       "Each box names its part on a second line, and the boxes of each part share a color.")


@figure("a20-front-chapter-graph", size=(FULL, 2.2), alt=ALT)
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
