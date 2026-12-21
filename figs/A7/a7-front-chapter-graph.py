"""A7, front matter, fig:a7-chapter-graph. The thirteen chapters of A7 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the list of chapter uses below. It draws an arrow only when no path of other arrows already gives it, checks that
the uses form no cycle, and checks that each reading path of the front matter holds every chapter that it uses.
Sections 10.1 to 10.3 and Section 10.4 are used without the rest of Chapter 10, so the program checks the paths with
these sections as separate units. Chapter 11 uses only Sections 10.1 to 10.3, so its arrow from Chapter 10 is dashed.
It also checks that no arrow crosses a box.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Spectrum", 2: "2 Localization", 3: "3 Noetherian", 4: "4 Primary", 5: "5 Integral",
          6: "6 Nullstellensatz", 7: "7 Principal ideal", 8: "8 Completion", 9: "9 Hilbert-Samuel",
          10: "10 Dedekind", 11: "11 Regular", 12: "12 Flatness", 13: "13 Gröbner"}
PART = {1: "I", 2: "I", 3: "II", 4: "II", 5: "III", 6: "III", 7: "IV", 8: "IV", 9: "IV", 10: "V", 11: "V",
        12: "VI", 13: "VI"}
# The units that each unit uses, from the section plans of docs/plan/48_a7.md, Section 3. "10a" is Sections 10.1 to
# 10.3 (valuation rings and discrete valuation rings), "10b" is Section 10.4 (Dedekind domains), and "10" is the rest
# of Chapter 10. One proposition of Section 12.2, that flat means torsion-free over a Dedekind domain, also uses
# Section 10.4; the text says so there, and it is not counted as a use.
USES = {1: [], 2: [1], 3: [2], 4: [2, 3], 5: [2, 3], 6: [5], 7: [3, 4], 8: [3], 9: [7, 8], "10a": [5],
        "10b": ["10a"], 10: ["10b"], 11: [6, 9, "10a"], 12: [5, 7, 8], 13: [4, 6, 9]}
CHAPTER = {u: int(str(u).rstrip("ab")) for u in USES}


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


# No cycle: every use points back to a unit of an earlier chapter, or from a later part of Chapter 10 to an earlier.
assert all(CHAPTER[u] < CHAPTER[c] or (u, c) in {("10a", "10b"), ("10b", 10)} for c, us in USES.items() for u in us)
# The reading paths of the front matter contain every unit that they use.
CORE = chapters(1, 2, 3, 4)
PATHS = {"core": CORE, "milestone": CORE | chapters(7, 8, 9),
         "G7": CORE | chapters(5, 6, 7, 8, 9, 11) | {"10a"}, "T2": CORE | chapters(5, 10),
         "G13": CORE | chapters(5, 7, 8, 12) | {"10a", "10b"},
         "A16": chapters(*range(1, 10)) | {"10a"} | chapters(11, 12), "one semester": chapters(*range(1, 8))}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 5), (3, 8), (4, 7), (5, 6), (5, 10), (5, 12), (6, 11), (6, 13),
                  (7, 9), (7, 12), (8, 9), (8, 12), (9, 11), (9, 13), (10, 11)]
assert all(reaches(ARROWS, a, b) for a, b in EDGES)   # every use is shown by a path of arrows
DASHED = {(10, 11)}   # Chapter 11 uses only Sections 10.1 to 10.3 of Chapter 10

# The layout: one row for each depth, in centimeters. Chapters 1, 2 and 3 form the top row, and Chapters 4, 8, 5
# and 10 hang from Chapter 3. The boxes of a row do not overlap, each box is wide enough for its title, and every
# arrow goes down or right along a row to the next box.
ROW = {1: 0, 2: 0, 3: 0, 4: 1, 8: 1, 5: 1, 10: 1, 7: 2, 12: 2, 6: 2, 9: 3, 13: 4, 11: 4}
X = {1: 1.5, 2: 4.9, 3: 8.3, 4: 1.5, 8: 4.9, 5: 8.3, 10: 11.7, 7: 1.5, 12: 6.2, 6: 9.6, 9: 3.2, 13: 6.6, 11: 11.7}
BW = {c: 2.8 for c in TITLES}
BH, STEP = 0.84, 1.4
Y = {c: -STEP * ROW[c] for c in TITLES}
for r in range(5):
    row = sorted((X[c] - BW[c] / 2, X[c] + BW[c] / 2) for c in TITLES if ROW[c] == r)
    assert all(a[1] + 0.4 < b[0] for a, b in zip(row, row[1:]))
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW[c] for c in TITLES)
assert all(ROW[a] < ROW[b] or (ROW[a] == ROW[b] and X[a] < X[b]) for a, b in ARROWS)
# An arrow along a row joins two neighbours, with no box between them.
assert all(not any(ROW[c] == ROW[a] and X[a] < X[c] < X[b] for c in TITLES) for a, b in ARROWS if ROW[a] == ROW[b])


def ends(a, b):
    """The ends of the arrow from box a to box b: right side to left side along a row, else bottom to top."""
    if ROW[a] == ROW[b]:
        return (X[a] + BW[a] / 2 + 0.05, Y[a]), (X[b] - BW[b] / 2 - 0.05, Y[b])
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

# There are five series colors, so Part VI is drawn in ink, on a light gray.
COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4", "V": "series5", "VI": "ink"}

ALT = ("Thirteen boxes, one for each chapter, in five rows. Chapters 1, 2 and 3 stand in the top row, each with an "
       "arrow to the next. Chapter 3 has arrows down to Chapters 4, 8 and 5, and Chapter 5 an arrow right to "
       "Chapter 10. Chapter 4 has an arrow down to Chapter 7, and Chapter 5 arrows down to Chapters 12 and 6. "
       "Chapter 7 has an arrow right to Chapter 12, and Chapter 8 arrows down to Chapter 12 and to Chapter 9. "
       "Chapter 7 also has an arrow down to Chapter 9. In the bottom row, Chapter 13 has arrows from Chapters 9 and "
       "6, and Chapter 11 has arrows from Chapters 9 and 6 and a dashed arrow from Chapter 10. Each box names its "
       "part on a second line, and the boxes of each part share a color.")


@figure("a7-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
def chapter_graph(c):
    for ch, title in TITLES.items():
        x, y, w, col = X[ch], Y[ch], BW[ch], COLOR[PART[ch]]
        c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.12, color=col, width=0.6,
                       fill=tint(col, 0.88))
        c.text((x, y + 0.19), title, size="footnotesize")
        c.text((x, y - 0.19), f"Part {PART[ch]}", size="footnotesize", color="muted")
    for a, b in ARROWS:
        p, q = ends(a, b)
        c.arrow(p, q, width=0.6, dash="dashed" if (a, b) in DASHED else "solid")
