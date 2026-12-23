"""D4, front matter, fig:d4-chapter-graph. The twelve chapters of D4 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the list of chapter uses below. It draws an arrow only when no path of other arrows already gives it, checks that
the uses form no cycle, and checks that each reading path of the front matter holds every chapter that it uses.
Chapter 12 uses only Sections 8.1 and 8.2 of Chapter 8, and Sections 12.6 and 12.7 use only Chapter 1, so the program
checks the paths with these sections as separate units.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 First moment", 2: "2 Alterations", 3: "3 Second moment", 4: "4 Random graphs", 5: "5 Local lemma",
          6: "6 Dependent choice", 7: "7 Martingales", 8: "8 Correlation", 9: "9 Janson", 10: "10 Discrepancy",
          11: "11 Derandomization", 12: "12 Thresholds"}
PART = {c: "I" if c <= 3 else "II" if c <= 6 else "III" if c <= 9 else "IV" for c in TITLES}
# The units that each unit uses, from the section plans of docs/plan/45_d4.md, Section 3. "8a" is Sections 8.1 and
# 8.2, "8" is the rest of Chapter 8, "12b" is Sections 12.6 and 12.7, and "12" is the rest of Chapter 12.
USES = {1: [], 2: [1], 3: [1], 4: [1, 3], 5: [1], 6: [1], 7: [4], "8a": [4], 8: ["8a"], 9: [3, 4, 8], 10: [1],
        11: [1, 10], 12: [4, "8a"], "12b": [1]}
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


# No cycle: every use points back to a unit of an earlier chapter, or from 8 to 8a.
assert all(CHAPTER[u] < CHAPTER[c] or (u, c) == ("8a", 8) for c, us in USES.items() for u in us)
# The reading paths of the front matter contain every unit that they use.
PATHS = {"core": chapters(1, 2, 3, 4), "milestone": chapters(1, 3, 4, 12) | {"8a"},
         "random graphs": chapters(1, 2, 3, 4, 7, 8, 9), "extremal": chapters(1, 2, 3, 4, 6, 7, 12) | {"8a", "12b"},
         "algorithms": chapters(1, 5, 10, 11), "one semester": chapters(1, 2, 3, 4, 5, 7, 8, 9)}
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
assert ARROWS == [(1, 2), (1, 3), (1, 5), (1, 6), (1, 10), (3, 4), (4, 7), (4, 8), (8, 9), (8, 12), (10, 11)]
assert all(reaches(ARROWS, a, b) for a, b in EDGES)   # every use is shown by a path of arrows

# The layout: one row for each depth of the tree, in centimetres. The boxes of a row do not overlap, and each box is
# wide enough for its title.
ROW = {1: 0, 2: 1, 3: 1, 5: 1, 6: 1, 10: 1, 4: 2, 11: 2, 7: 3, 8: 3, 9: 4, 12: 4}
X = {2: 1.15, 3: 3.7, 5: 6.25, 6: 9.05, 10: 11.85, 1: 6.25, 4: 3.7, 11: 11.7, 7: 2.2, 8: 5.2, 9: 3.8, 12: 6.6}
BW = {c: 2.3 for c in TITLES} | {4: 2.6, 6: 2.8, 11: 2.8}   # 4 is wider for its Vietnamese title
BH, STEP = 0.85, 1.4
Y = {c: -STEP * ROW[c] for c in TITLES}
for r in range(5):
    row = sorted((X[c] - BW[c] / 2, X[c] + BW[c] / 2) for c in TITLES if ROW[c] == r)
    assert all(a[1] + 0.2 < b[0] for a, b in zip(row, row[1:]))
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW[c] for c in TITLES)
assert all(ROW[a] < ROW[b] for a, b in ARROWS)   # every arrow goes down

COLOUR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4"}

ALT = ("Twelve boxes, one for each chapter, arranged as a tree that grows downwards from Chapter 1 at the top. "
       "Chapter 1 has arrows to Chapters 2, 3, 5, 6 and 10 in the second row. Chapter 3 has an arrow to Chapter 4, "
       "and Chapter 10 an arrow to Chapter 11, in the third row. Chapter 4 has arrows to Chapters 7 and 8 in the "
       "fourth row, and Chapter 8 has arrows to Chapters 9 and 12 in the bottom row; the arrow to Chapter 12 is "
       "dashed. Each box names its part on a second line, and the boxes of each part share a color.")


@figure("d4-front-chapter-graph", size=(FULL, 2.75), alt=ALT)
def chapter_graph(c):
    for ch, title in TITLES.items():
        x, y, w, col = X[ch], Y[ch], BW[ch], COLOUR[PART[ch]]
        c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.12, color=col, width=0.6,
                       fill=tint(col, 0.88))
        c.text((x, y + 0.19), title, size="footnotesize")
        c.text((x, y - 0.19), f"Part {PART[ch]}", size="footnotesize", color="muted")
    for a, b in ARROWS:
        p = (X[a], Y[a] - BH / 2 - 0.05)
        q = (X[b], Y[b] + BH / 2 + 0.05)
        c.arrow(p, q, width=0.6, dash="dashed" if (a, b) == (8, 12) else "solid")
