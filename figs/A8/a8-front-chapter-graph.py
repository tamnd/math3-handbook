"""A8, front matter, fig:a8-chapter-graph. The eleven chapters of A8 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the list of chapter uses below. It draws an arrow only when no path of other arrows already gives it, checks that
the uses form no cycle, and checks that each reading path of the front matter holds every chapter that it uses.
Sections 6.1 to 6.4 and Sections 7.1 to 7.5 are used without the rest of their chapters, so the program checks the
paths with these sections as separate units. Sections 7.1 to 7.5 use only the core, so the arrow from Chapter 4 to
Chapter 7 is not drawn: the path through Chapter 5 gives it, and the reading paths of the text say which sections of
Chapter 7 need Chapter 5.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Representations", 2: "2 Maschke", 3: "3 Characters", 4: "4 Tables", 5: "5 Induction",
          6: "6 Mackey", 7: "7 Burnside", 8: "8 Symmetric group", 9: "9 Young tableaux", 10: "10 Real or not",
          11: "11 Modular"}
PART = {1: "I", 2: "I", 3: "II", 4: "II", 5: "III", 6: "III", 7: "III", 8: "IV", 9: "IV", 10: "V", 11: "V"}
# The units that each unit uses, from the section plans of docs/plan/46_a8.md, Section 3. "6a" is Sections 6.1 to
# 6.4, "6" is the rest of Chapter 6, "7a" is Sections 7.1 to 7.5, and "7" is the rest of Chapter 7. The last example
# of Section 10.4 and the last exercise of Chapter 11 also use Chapters 8 and 9; the text says so there, and they are
# not counted as uses.
USES = {1: [], 2: [1], 3: [2], 4: [3], 5: [4], "6a": [5], 6: ["6a"], "7a": [4], 7: ["7a", 5], 8: [5, "6a"],
        9: [8], 10: [4], 11: [4]}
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


# No cycle: every use points back to a unit of an earlier chapter, or from a whole chapter to its first sections.
assert all(CHAPTER[u] < CHAPTER[c] or (u, c) in {("6a", 6), ("7a", 7)} for c, us in USES.items() for u in us)
# The reading paths of the front matter contain every unit that they use.
CORE = chapters(1, 2, 3, 4)
PATHS = {"core": CORE, "milestone": CORE | {"7a"}, "symmetric groups": CORE | chapters(5, 8, 9) | {"6a"},
         "real": CORE | chapters(10), "modular": CORE | chapters(11),
         "A15": CORE | chapters(5, 6, 7, 11), "D6": CORE | chapters(5, 8, 9) | {"6a"},
         "one semester": CORE | chapters(5, 7) | {"6a"}}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (4, 10), (4, 11), (5, 6), (5, 7), (6, 8), (8, 9)]
assert all(reaches(ARROWS, a, b) for a, b in EDGES)   # every use is shown by a path of arrows
DASHED = {(6, 8)}   # Chapter 8 uses only Sections 6.1 to 6.4 of Chapter 6

# The layout: one row for each depth, in centimeters. Chapters 1, 2 and 3 form the top row, Chapter 4 sits below
# Chapter 3, and the later chapters hang from Chapter 4. The boxes of a row do not overlap, each box is wide enough
# for its title, and every arrow goes down a row or right along a row.
ROW = {1: 0, 2: 0, 3: 0, 4: 1, 5: 2, 10: 2, 11: 2, 7: 3, 6: 3, 8: 4, 9: 4}
X = {1: 1.5, 2: 4.9, 3: 8.3, 4: 8.3, 5: 4.9, 10: 8.3, 11: 11.7, 7: 1.5, 6: 4.9, 8: 4.9, 9: 8.3}
BW = {c: 2.8 for c in TITLES}
BH, STEP = 0.84, 1.4
Y = {c: -STEP * ROW[c] for c in TITLES}
for r in range(5):
    row = sorted((X[c] - BW[c] / 2, X[c] + BW[c] / 2) for c in TITLES if ROW[c] == r)
    assert all(a[1] + 0.4 < b[0] for a, b in zip(row, row[1:]))
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW[c] for c in TITLES)
assert all(ROW[a] < ROW[b] or (ROW[a] == ROW[b] and X[a] < X[b]) for a, b in ARROWS)

COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4", "V": "series5"}

ALT = ("Eleven boxes, one for each chapter. Chapters 1, 2 and 3 stand in the top row, each with an arrow to the "
       "next, and Chapter 3 has an arrow down to Chapter 4. Chapter 4 has arrows down to Chapters 5, 10 and 11. "
       "Chapter 5 has arrows down to Chapters 6 and 7. Chapter 6 has a dashed arrow down to Chapter 8, and Chapter 8 "
       "an arrow right to Chapter 9 in the bottom row. Each box names its part on a second line, and the boxes of "
       "each part share a color.")


@figure("a8-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
def chapter_graph(c):
    for ch, title in TITLES.items():
        x, y, w, col = X[ch], Y[ch], BW[ch], COLOR[PART[ch]]
        c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.12, color=col, width=0.6,
                       fill=tint(col, 0.88))
        c.text((x, y + 0.19), title, size="footnotesize")
        c.text((x, y - 0.19), f"Part {PART[ch]}", size="footnotesize", color="muted")
    for a, b in ARROWS:
        if ROW[a] == ROW[b]:
            p, q = (X[a] + BW[a] / 2 + 0.05, Y[a]), (X[b] - BW[b] / 2 - 0.05, Y[b])
        else:
            p, q = (X[a], Y[a] - BH / 2 - 0.05), (X[b], Y[b] + BH / 2 + 0.05)
        c.arrow(p, q, width=0.6, dash="dashed" if (a, b) in DASHED else "solid")
