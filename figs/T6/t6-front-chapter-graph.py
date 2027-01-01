"""T6, front matter, fig:t6-chapter-graph. The twelve chapters of T6 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the chapter uses of docs/plan/113_t6.md, Section 4. It draws an arrow only when no path of other arrows
already gives it, and checks that the uses form no cycle. It then checks the table of section uses of the same
section: the chapter uses are exactly the chapters that the section uses reach, each section use is shown by a path
of arrows, and each reading path of the front matter holds every section that its sections use. It also checks that
no arrow crosses a box.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Tate cohomology", 2: "2 Class formations", 3: "3 Local cohomology", 4: "4 Local reciprocity",
          5: "5 Lubin-Tate", 6: "6 Adeles, ideles", 7: "7 Idele cohomology", 8: "8 Artin reciprocity",
          9: "9 Class fields", 10: "10 Chebotarev", 11: "11 Brauer groups", 12: "12 Tate duality"}
PART = {1: "I", 2: "I", 3: "II", 4: "II", 5: "II", 6: "III", 7: "III", 8: "III", 9: "III", 10: "IV", 11: "IV",
        12: "IV"}
# The chapters whose proofs each chapter uses, from Section 4 of the plan.
USES = {1: [], 2: [1], 3: [1, 2], 4: [2, 3], 5: [4], 6: [], 7: [1, 3, 4, 6], 8: [2, 3, 4, 5, 6, 7],
        9: [1, 2, 6, 7, 8], 10: [6, 8, 9], 11: [2, 3, 6, 7, 8], 12: [1, 2, 3, 4, 5, 7, 11]}
# The sections whose proofs and definitions each section uses, from the table of Section 4 of the plan. Opening
# sections, sections that compute, and sections that only state results have no line.
SECTION_USES = {
    "1.2": [], "1.3": ["1.2"], "1.4": ["1.2", "1.3"], "1.5": ["1.3", "1.4"], "1.6": ["1.3", "1.4"],
    "1.7": ["1.6"], "1.8": ["1.3", "1.4", "1.5"],
    "2.2": ["1.3", "1.4", "1.5", "1.6"], "2.3": ["1.4", "1.5", "1.8", "2.2"], "2.4": ["1.5", "2.2"],
    "2.5": ["1.5", "2.2", "2.3", "2.4"], "2.6": ["1.5", "2.2", "2.4", "2.5"], "2.7": ["1.5", "2.5", "2.6"],
    "3.2": ["1.4", "1.5"], "3.3": ["1.4", "1.6", "1.8", "3.2"], "3.4": ["1.4", "1.7", "3.3"],
    "3.5": ["1.5", "2.4", "3.2", "3.3", "3.4"], "3.6": ["1.6", "2.4"], "3.7": ["3.2", "3.5", "3.6"],
    "4.2": ["2.3", "2.5", "3.5", "3.6"], "4.3": ["2.5", "3.3", "3.6", "4.2"], "4.4": ["2.6", "4.2"],
    "4.5": ["2.7", "3.4", "4.2", "4.3"], "4.6": ["3.2", "4.2", "4.5"], "4.7": ["4.3", "4.6"],
    "5.2": [], "5.3": ["5.2"], "5.4": ["5.3"], "5.5": ["4.3", "5.3", "5.4"],
    "5.6": ["4.2", "4.3", "4.5", "5.4", "5.5"], "5.7": ["4.2", "5.4", "5.6"], "5.8": ["5.3", "5.4", "5.7"],
    "6.2": [], "6.3": ["6.2"], "6.4": ["6.3"], "6.5": ["6.2", "6.3", "6.4"], "6.6": ["6.5"], "6.7": ["6.5", "6.6"],
    "6.8": ["6.5"],
    "7.2": ["1.4", "1.5", "3.3", "6.5", "6.8"], "7.3": ["1.5", "1.7", "6.5"],
    "7.4": ["1.7", "3.4", "3.6", "6.5", "6.6", "6.8", "7.2", "7.3"], "7.5": ["3.2", "6.5", "6.6", "7.4"],
    "7.6": ["4.5", "7.4", "7.5"], "7.7": ["1.4", "1.5", "7.2", "7.4", "7.6"], "7.8": ["1.6", "7.7"],
    "8.2": ["3.5", "6.8", "7.2", "7.7"], "8.3": ["2.5", "3.6", "4.3", "4.4", "5.5", "5.6", "7.4", "7.7", "8.2"],
    "8.4": ["2.3", "2.4", "3.5", "7.7", "8.2", "8.3"], "8.5": ["2.5", "4.2", "6.7", "8.4"],
    "8.6": ["4.3", "5.7", "6.7", "8.5"], "8.7": ["4.6", "4.7", "8.5"],
    "9.2": ["2.7", "6.7", "7.5", "8.5"], "9.3": ["6.7", "9.2"], "9.4": ["8.6", "9.3"], "9.5": ["6.6", "8.6", "9.3"],
    "9.6": ["1.7", "7.3", "8.6", "9.5"], "9.7": ["1.5", "2.6", "9.5"], "9.8": ["9.5", "9.6"],
    "10.2": ["6.7"], "10.3": ["8.6", "9.3", "10.2"], "10.4": ["10.2", "10.3"], "10.5": ["8.6", "10.4"],
    "10.6": ["10.5"], "10.7": ["10.6"],
    "11.2": ["3.5", "3.6", "3.7", "6.5", "8.3"], "11.3": ["3.5", "3.7", "8.3", "11.2"], "11.4": ["7.4", "7.8"],
    "11.5": ["7.4", "8.5"], "11.6": ["11.4"], "11.7": ["2.3", "7.2", "7.8", "8.4", "11.2"],
    "12.2": ["3.2", "3.5", "4.6"], "12.3": ["2.3", "3.5", "12.2"], "12.4": ["1.5", "4.5", "5.6", "12.2", "12.3"],
    "12.5": ["5.6", "12.2", "12.4"], "12.6": ["1.6", "3.6", "12.4", "12.5"], "12.7": ["7.4", "11.5"],
    "12.8": ["12.2"],
}

assert all(u < c for c, us in USES.items() for u in us)       # no cycle
EDGES = {(u, c) for c, us in USES.items() for u in us}


def chapter(s):
    """The chapter of a section number such as "4.6"."""
    return int(s.split(".")[0])


# The chapter uses are exactly the other chapters that the section uses of each chapter name.
assert all(sorted({chapter(u) for s, us in SECTION_USES.items() if chapter(s) == c for u in us} - {c}) == USES[c]
           for c in TITLES), "the chapter table and the section table differ"
# A section uses only sections that come before it.
assert all(tuple(map(int, u.split("."))) < tuple(map(int, s.split("."))) for s, us in SECTION_USES.items()
           for u in us)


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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (4, 7), (5, 8), (6, 7), (7, 8), (8, 9), (8, 11), (9, 10),
                  (11, 12)], ARROWS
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
MILESTONE = (sections(1, 2, 8) | sections(2, 2, 7) | sections(3, 2, 6) | sections(4, 2, 5) | sections(5, 2, 6)
             | sections(6, 2, 8) | sections(7, 2, 7) | sections(8, 2, 5))
LOCAL = sections(1, 2, 8) | sections(2, 2, 7) | sections(3, 2, 7) | sections(4, 2, 7) | sections(5, 2, 7)
CLASS_FIELDS = MILESTONE | {"5.7", "8.6", "9.2", "9.3"}
FIRST = LOCAL | sections(12, 2, 5)
SECOND = (sections(6, 2, 8) | sections(7, 2, 8) | sections(8, 2, 7) | sections(9, 2, 7) | sections(10, 2, 7))
PATHS = {
    "milestone": MILESTONE,
    "local": LOCAL,
    "Hilbert class field": CLASS_FIELDS | {"9.5", "9.6"},
    "Chebotarev": CLASS_FIELDS | sections(10, 2, 7),
    "Brauer group": MILESTONE | {"3.7", "7.8"} | sections(11, 2, 7),
    "local Tate duality": (sections(1, 2, 8) | sections(2, 2, 7) | sections(3, 2, 6) | sections(4, 2, 6)
                           | sections(5, 2, 6) | sections(12, 2, 6)),
    "first semester": FIRST,
    "two semesters": FIRST | SECOND,
}
assert all(closure(p) == p for p in PATHS.values()), [(k, sorted(closure(p) - p)) for k, p in PATHS.items()
                                                       if closure(p) != p]
assert all(s in SECTION_USES for p in PATHS.values() for s in p)

# The layout, in centimeters: four rows and four columns, read as a snake. Parts I and II begin along the top row
# with Chapters 1 to 4. Chapter 5 hangs below Chapter 4 at the right end of the second row, and Chapters 6 and 7
# stand to its left, with Chapter 6 alone in its column. Chapter 8 hangs below Chapter 7, and the third row runs
# back to the left through Chapters 9 and 10. Chapter 11 hangs below Chapter 8, and Chapter 12 stands to its right.
# The arrows 4 -> 7 and 5 -> 8 go down one row and one column to the left.
CELL = {1: (0, 0), 2: (0, 1), 3: (0, 2), 4: (0, 3), 6: (1, 1), 7: (1, 2), 5: (1, 3), 10: (2, 0), 9: (2, 1),
        8: (2, 2), 11: (3, 2), 12: (3, 3)}
ROW = {c: r for c, (r, k) in CELL.items()}
COL = {c: k for c, (r, k) in CELL.items()}
COLW = [2.95, 2.85, 3.65, 3.55]
GAP = 0.3
X = {c: 0.025 + sum(COLW[:k]) + GAP * k + COLW[k] / 2 for c, (r, k) in CELL.items()}
BW = {c: COLW[k] for c, (r, k) in CELL.items()}
BH, STEP = 0.84, 1.45
Y = {c: -STEP * ROW[c] for c in TITLES}
assert sum(COLW) + 3 * GAP + 0.05 < 13.95 + 1e-9        # as wide as four columns of 3.25 cm
for r in range(4):
    row = sorted((X[c] - BW[c] / 2, X[c] + BW[c] / 2) for c in TITLES if ROW[c] == r)
    assert all(a[1] + 0.2 < b[0] for a, b in zip(row, row[1:]))
assert len(set(CELL.values())) == len(CELL) == len(TITLES)
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW[c] for c in TITLES)
# The widths of the Vietnamese titles in footnotesize, in centimeters, as text_size gives them. The widest are
# "3 Đối đồng điều địa phương" (3.51) and "4 Thuận nghịch địa phương" (3.44).
VI_WIDTH = {1: 2.71, 2: 1.92, 3: 3.51, 4: 3.44, 5: 1.78, 6: 2.0, 7: 2.86, 8: 2.79, 9: 1.70, 10: 1.93, 11: 2.0,
            12: 2.21}
assert all(VI_WIDTH[c] + 0.1 < BW[c] for c in TITLES)
# An arrow along a row joins two neighbouring boxes. Every other arrow goes down one row, straight or to the
# neighbouring column.
assert all((ROW[a] == ROW[b] and abs(COL[a] - COL[b]) == 1) or (ROW[b] == ROW[a] + 1 and abs(COL[a] - COL[b]) <= 1)
           for a, b in ARROWS)


def ends(a, b):
    """The ends of the arrow from box a to box b: from the side of a to the facing side of b along a row; from the
    bottom of a to the top of b straight down; and to a box one column over, from the bottom of a near the side of
    b to the top of b near the side of a."""
    if ROW[a] == ROW[b]:
        s = 1 if X[b] > X[a] else -1
        return (X[a] + s * (BW[a] / 2 + 0.05), Y[a]), (X[b] - s * (BW[b] / 2 + 0.05), Y[b])
    if COL[a] == COL[b]:
        return (X[a], Y[a] - BH / 2 - 0.05), (X[b], Y[b] + BH / 2 + 0.05)
    s = 1 if X[b] > X[a] else -1
    return ((X[a] + s * (BW[a] / 2 - 0.4), Y[a] - BH / 2 - 0.05),
            (X[b] - s * (BW[b] / 2 - 0.4), Y[b] + BH / 2 + 0.05))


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

ALT = ("Twelve boxes, one for each chapter, in four rows. The top row holds Chapters 1, 2, 3 and 4, with arrows "
       "from left to right. Chapter 4 has an arrow down to Chapter 5 at the right end of the second row, and an "
       "arrow down and to the left to Chapter 7. In the second row Chapter 6 has an arrow to Chapter 7, its right "
       "neighbour. Chapters 7 and 5 have arrows down to Chapter 8 in the third row, which runs to the left through "
       "Chapters 9 and 10. Chapter 8 also has an arrow down to Chapter 11 in the bottom row, and Chapter 11 has an "
       "arrow to Chapter 12 on its right. Each box names its part on a second line, and the boxes of each part "
       "share a color.")


@figure("t6-front-chapter-graph", size=(FULL, 2.3), alt=ALT)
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
