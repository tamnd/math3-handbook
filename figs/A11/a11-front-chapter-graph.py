"""A11, front matter, fig:a11-chapter-graph. The twelve chapters of A11 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the chapter uses of docs/plan/111_a11.md, Section 4.4. It draws an arrow only when no path of other arrows
already gives it, and checks that the uses form no cycle. It then checks the section uses of Section 4.5: the chapter
uses are exactly the chapters that the section uses reach, each section use is shown by a path of arrows, and each
reading path of the front matter holds every section that its sections use. It also checks that no arrow crosses a
box.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Group schemes", 2: "2 Linear groups", 3: "3 Jordan", 4: "4 Tori", 5: "5 Quotients",
          6: "6 Borel subgroups", 7: "7 Root data", 8: "8 Bruhat", 9: "9 Isomorphism", 10: "10 Existence",
          11: "11 Representations", 12: "12 Forms, dual group"}
PART = {1: "I", 2: "I", 3: "I", 4: "I", 5: "II", 6: "II", 7: "III", 8: "III", 9: "IV", 10: "IV", 11: "V",
        12: "V"}
# The chapters whose proofs each chapter uses, from the table of Section 4.4 of the plan.
USES = {1: [], 2: [1], 3: [2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [4, 5], 7: [4, 5, 6], 8: [5, 7], 9: [6, 7, 8],
        10: [2, 7, 9], 11: [1, 2, 5, 8, 9, 10], 12: [2, 4, 9, 10]}
# The sections whose proofs and definitions each section uses, from Section 4.5 of the plan. Opening sections,
# closing sections and sections that only state or compute examples have no line.
SECTION_USES = {
    "1.2": [], "1.3": ["1.2"], "1.4": ["1.2", "1.3"], "1.5": ["1.2"], "1.6": ["1.5"], "1.7": ["1.3", "1.6"],
    "1.8": ["1.3", "1.5"],
    "2.2": ["1.4", "1.7"], "2.3": ["2.2"], "2.4": ["2.3"], "2.5": ["1.5", "2.2"], "2.6": ["2.5"],
    "2.7": ["2.4", "2.5"], "2.8": ["1.6", "1.7", "2.5"],
    "3.2": ["2.2"], "3.3": ["2.5", "3.2"], "3.4": ["3.3"], "3.5": ["3.3", "3.4"], "3.6": ["3.4"], "3.7": ["3.3"],
    "4.2": ["1.2", "3.3"], "4.3": ["4.2"], "4.4": ["2.3", "4.3"], "4.5": ["4.3"], "4.6": ["2.5", "2.6", "4.5"],
    "4.7": ["2.3", "3.4", "4.3"],
    "5.2": ["1.4", "2.5"], "5.3": ["2.4", "2.7"], "5.4": ["5.2", "5.3"], "5.5": ["2.3", "3.4"],
    "5.6": ["3.5", "4.4", "4.5", "5.5"], "5.7": ["5.4", "5.5"], "5.8": ["3.4"],
    "6.2": ["5.4", "5.6", "5.7"], "6.3": ["4.6", "6.2"], "6.4": ["6.3"], "6.5": ["4.4", "6.3"],
    "6.6": ["6.2", "6.5"],
    "7.2": [], "7.3": ["4.3", "4.4", "4.5", "4.7", "5.2", "5.4", "5.6", "6.2", "6.3", "6.4", "6.5", "6.6"],
    "7.4": ["4.6", "4.7", "6.3", "7.2", "7.3"], "7.5": ["7.4"], "7.6": ["7.5"], "7.7": ["7.4", "7.6"],
    "8.2": ["5.3", "7.3", "7.5"], "8.3": ["8.2"], "8.4": ["5.3", "8.2"], "8.5": ["8.2"],
    "8.6": ["7.4", "7.6", "8.2"], "8.7": ["8.2"],
    "9.2": ["7.3", "7.4"], "9.3": ["9.2"], "9.4": ["7.6", "9.3"], "9.5": ["8.3", "9.4"], "9.6": ["8.4", "9.5"],
    "9.7": ["9.6"], "9.8": ["6.2", "9.2", "9.6"],
    "10.2": [], "10.3": ["10.2"], "10.4": ["10.3"], "10.5": ["9.4", "10.4"], "10.6": ["2.3", "7.4", "10.5"],
    "10.7": ["10.5"],
    "11.2": ["5.4", "8.4"], "11.3": ["5.5", "8.4", "9.6", "10.6", "11.2"], "11.4": ["9.6", "10.4", "11.3"],
    "11.5": ["2.8", "11.3"], "11.6": ["1.3", "11.3"], "11.7": ["11.6"],
    "12.2": [], "12.3": ["12.2"], "12.4": ["12.3"], "12.5": ["4.2", "12.2"], "12.6": ["9.6", "10.6", "12.3"],
    "12.7": ["2.4", "2.7", "12.3"], "12.8": ["9.7"],
}

assert all(u < c for c, us in USES.items() for u in us)       # no cycle
EDGES = {(u, c) for c, us in USES.items() for u in us}


def chapter(s):
    """The chapter of a section number such as "4.6"."""
    return int(s.split(".")[0])


# The chapter uses are exactly the other chapters that the section uses of each chapter name.
assert all(sorted({chapter(u) for s, us in SECTION_USES.items() if chapter(s) == c for u in us} - {c}) == USES[c]
           for c in TITLES), "the chapter table and the section table differ"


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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (10, 12)]
assert all(reaches(ARROWS, a, b) for a, b in EDGES)

# Every use of a section of another chapter is shown by a path of arrows.
assert all(chapter(u) == chapter(s) or reaches(ARROWS, chapter(u), chapter(s))
           for s, us in SECTION_USES.items() for u in us)


def sections(c, a, b):
    """Sections c.a to c.b."""
    return {f"{c}.{k}" for k in range(a, b + 1)}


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
MILESTONE = (sections(1, 2, 7) | sections(2, 2, 7) | sections(3, 2, 5) | sections(4, 2, 7) | sections(5, 2, 7)
             | sections(6, 2, 6) | sections(7, 2, 6) | sections(8, 2, 4) | sections(9, 2, 6) | sections(10, 2, 6))
OTHER_FIELDS = MILESTONE | {"12.2", "12.3", "12.6"}
PATHS = {
    "milestone": MILESTONE,
    "other fields": OTHER_FIELDS,
    "representations": MILESTONE | {"2.8"} | sections(11, 2, 7),
    "arithmetic": OTHER_FIELDS | {"9.7", "12.4", "12.5", "12.7", "12.8"},
    "one semester": {s for s in MILESTONE if chapter(s) <= 8},
}
assert all(closure(p) == p for p in PATHS.values()), [k for k, p in PATHS.items() if closure(p) != p]
assert all(s in SECTION_USES for p in PATHS.values() for s in p)

# The layout, in centimeters: four rows and four columns, read as a snake. Part I runs along the top row from
# Chapter 1 to Chapter 4. Chapter 5 hangs below Chapter 4, and the second row runs back to the left through
# Chapters 6, 7 and 8. Chapter 9 hangs below Chapter 8, and the third row runs to the right through Chapters 10
# and 11. Chapter 12 hangs below Chapter 10. Every arrow goes down, or along a row to the next box.
CELL = {1: (0, 0), 2: (0, 1), 3: (0, 2), 4: (0, 3), 8: (1, 0), 7: (1, 1), 6: (1, 2), 5: (1, 3), 9: (2, 0),
        10: (2, 1), 11: (2, 2), 12: (3, 1)}
ROW = {c: r for c, (r, k) in CELL.items()}
COL = {c: k for c, (r, k) in CELL.items()}
COLW = [3.25, 3.25, 3.25, 3.25]
GAP = 0.3
X = {c: 0.025 + sum(COLW[:k]) + GAP * k + COLW[k] / 2 for c, (r, k) in CELL.items()}
BW = {c: COLW[k] for c, (r, k) in CELL.items()}
BH, STEP = 0.84, 1.3
Y = {c: -STEP * ROW[c] for c in TITLES}
for r in range(4):
    row = sorted((X[c] - BW[c] / 2, X[c] + BW[c] / 2) for c in TITLES if ROW[c] == r)
    assert all(a[1] + 0.2 < b[0] for a, b in zip(row, row[1:]))
assert len(set(CELL.values())) == len(CELL) == len(TITLES)
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW[c] for c in TITLES)
# The longest Vietnamese title, "12 Dạng, nhóm đối ngẫu", is 3.00 cm wide in footnotesize.
assert 3.00 + 0.1 < min(COLW)
# An arrow along a row joins two neighbouring boxes, and every other arrow goes straight down one row.
assert all((ROW[a] == ROW[b] and abs(COL[a] - COL[b]) == 1) or (ROW[b] == ROW[a] + 1 and COL[a] == COL[b])
           for a, b in ARROWS)


def ends(a, b):
    """The ends of the arrow from box a to box b: from the side of a to the facing side of b along a row, else from
    the bottom of a to the top of b."""
    if ROW[a] == ROW[b]:
        s = 1 if X[b] > X[a] else -1
        return (X[a] + s * (BW[a] / 2 + 0.05), Y[a]), (X[b] - s * (BW[b] / 2 + 0.05), Y[b])
    return (X[a], Y[a] - BH / 2 - 0.05), (X[b], Y[b] + BH / 2 + 0.05)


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

ALT = ("Twelve boxes, one for each chapter, in four rows that read as a snake. The top row holds Chapters 1, 2, 3 "
       "and 4, with arrows from left to right. Chapter 4 has an arrow down to Chapter 5 at the right end of the "
       "second row, and this row runs back to the left through Chapters 6, 7 and 8. Chapter 8 has an arrow down to "
       "Chapter 9 at the left end of the third row, which runs to the right through Chapters 10 and 11. Chapter 10 "
       "also has an arrow down to Chapter 12 in the bottom row. Each box names its part on a second line, and the "
       "boxes of each part share a color.")


@figure("a11-front-chapter-graph", size=(FULL, 2.2), alt=ALT)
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
