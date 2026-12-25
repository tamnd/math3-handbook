"""C8, front matter, fig:c8-chapter-graph. The eleven chapters of C8 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the list of chapter uses below. It draws an arrow only when no path of other arrows already gives it, checks that
the uses form no cycle, and checks that each reading path of the front matter holds every chapter that it uses.
Sections 3.1 to 3.3, Sections 8.1 to 8.3 and Sections 9.1 to 9.4 are used without the rest of their chapters, so the
program checks the paths with these sections as separate units. An arrow is dashed when the later chapter uses only
these first sections of the earlier one.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Newton, Kepler", 2: "2 Lagrange", 3: "3 Variations", 4: "4 Oscillations", 5: "5 Noether",
          6: "6 Rigid bodies", 7: "7 Hamilton", 8: "8 Canonical maps", 9: "9 Hamilton-Jacobi",
          10: "10 Liouville-Arnold", 11: "11 KAM"}
PART = {1: "I", 2: "I", 3: "I", 4: "II", 5: "II", 6: "II", 7: "III", 8: "III", 9: "III", 10: "IV", 11: "IV"}
# The units that each unit uses, from docs/plan/52_c8.md, Section 5 and the chapter entries of Section 3. "3a" is
# Sections 3.1 to 3.3, "8a" is Sections 8.1 to 8.3 and "9a" is Sections 9.1 to 9.4; 3, 8 and 9 are the rest of these
# chapters. Section 5.3 proves Noether's theorem a second time by Hamilton's principle, and Sections 5.6 and 5.8 use
# the effective potential and the Runge-Lenz vector of Chapter 1. Section 9.3 uses the variations of
# Section 3.2 and two definitions of Sections 3.4 and 3.7, which the front matter names. Section 8.4 uses the momentum map of Chapter 5. Section 9.5 uses Kepler's equation of
# Chapter 1 and Section 9.7 uses Maupertuis's principle of Section 3.7. Chapter 10 uses the brackets of Sections 8.1
# to 8.3, the generating functions of Sections 9.1 to 9.4 and the Kepler problem of Chapter 1. The symmetric top in
# Section 10.1 and the exercise on the Delaunay variables of Section 9.5 also use Chapters 6 and 9; the text says so
# there, and they are not counted as uses.
USES = {1: [], 2: [1], "3a": [2], 3: ["3a", 2], 4: [2, 1], 5: [2, 3, 1], 6: [5, 2], 7: [2],
        "8a": [7, 1], 8: ["8a", 5], "9a": ["8a", "3a"], 9: ["9a", 1, 3], 10: ["8a", "9a", 1], 11: [4, 10, "9a"]}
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


# No cycle: every use points back to a unit of an earlier chapter, or from a whole chapter to its first sections.
FIRST = {("3a", 3), ("8a", 8), ("9a", 9)}
assert all(CHAPTER[u] < CHAPTER[c] or (u, c) in FIRST for c, us in USES.items() for u in us)
# The reading paths of the front matter contain every unit that they use.
CORE = chapters(1, 2, 3)
MILESTONE = CORE | chapters(5, 7, 8, 10) | {"9a"}
PATHS = {"core": CORE, "Lagrangian": CORE | chapters(4, 5, 6),
         "Hamiltonian": chapters(1, 2, 7, 10) | {"3a", "8a", "9a"}, "milestone": MILESTONE,
         "C14": MILESTONE, "C18": CORE | chapters(4, 5, 7), "G16": MILESTONE | chapters(6),
         "one semester": CORE | chapters(4, 5, 7) | {"8a"}}
assert all(closure(p) == p for p in PATHS.values())

# The arrows between chapters: the uses between different chapters, without those that a path of other uses gives.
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
assert ARROWS == [(1, 2), (2, 3), (2, 4), (2, 7), (3, 5), (4, 11), (5, 6), (5, 8), (7, 8), (8, 9), (9, 10),
                  (10, 11)]
assert all(reaches(ARROWS, a, b) for a, b in EDGES)   # every use is shown by a path of arrows
# An arrow is dashed when every use along it is of the first sections only.
FULLUSE = {(CHAPTER[u], CHAPTER[c]) for c, us in USES.items() for u in us
           if CHAPTER[u] != CHAPTER[c] and not str(u).endswith("a")}
DASHED = {e for e in ARROWS if e not in FULLUSE}
assert DASHED == {(8, 9), (9, 10)}

# The layout, in centimeters: four columns and five rows. Each arrow goes right along a row or down a column, except
# two. The arrow from Chapter 4 to Chapter 11 runs right along the top row and then down the empty last column. The
# arrow from Chapter 2 to Chapter 7 leaves the arrow to Chapter 4 between the columns and runs down to the next row.
COL = {1: 0, 2: 1, 3: 1, 5: 1, 6: 1, 4: 2, 7: 2, 8: 2, 9: 2, 10: 2, 11: 3}
ROW = {1: 0, 2: 0, 4: 0, 3: 1, 7: 1, 5: 2, 8: 2, 6: 3, 9: 3, 10: 4, 11: 4}
XS = [1.5, 4.95, 8.4, 11.85]
X = {c: XS[COL[c]] for c in TITLES}
BW = {c: 2.92 for c in TITLES}
BH, STEP = 0.84, 1.4
Y = {c: -STEP * ROW[c] for c in TITLES}
assert len({(ROW[c], COL[c]) for c in TITLES}) == len(TITLES)        # one box in each place
assert all(XS[i] + 2.92 / 2 + 0.5 < XS[i + 1] - 2.92 / 2 for i in range(3))
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW[c] for c in TITLES)
BEND = {(4, 11), (2, 7)}
for a, b in ARROWS:
    if (a, b) in BEND:
        continue
    assert (ROW[a] == ROW[b] and COL[b] == COL[a] + 1) or (COL[a] == COL[b] and ROW[b] == ROW[a] + 1), (a, b)
# The bent arrow passes only through empty places of the last column.
assert all(not (COL[c] == 3 and ROW[c] < ROW[11]) for c in TITLES)
assert COL[4] == 2 and ROW[4] == 0 and COL[11] == 3
assert (COL[2], ROW[2]) == (1, 0) and (COL[7], ROW[7]) == (2, 1)
GAP = (XS[1] + XS[2]) / 2                                           # the middle between the columns of 2 and 7

COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4"}

ALT = ("Eleven boxes, one for each chapter, in four columns. Chapter 1 has an arrow to Chapter 2, and Chapter 2 "
       "arrows to Chapters 3, 4 and 7. Chapter 3 has an arrow down to Chapter 5. "
       "Chapter 5 has arrows to Chapters 6 and 8, and Chapter 7 an arrow down to Chapter 8. Dashed arrows lead from "
       "Chapter 8 to 9 and from 9 to 10. Chapters 4 and 10 have arrows to Chapter 11. Each box names its part on a "
       "second line, and the boxes of each part share a color.")


@figure("c8-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
def chapter_graph(c):
    for ch, title in TITLES.items():
        x, y, w, col = X[ch], Y[ch], BW[ch], COLOR[PART[ch]]
        c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.12, color=col, width=0.6,
                       fill=tint(col, 0.88))
        c.text((x, y + 0.19), title, size="footnotesize")
        c.text((x, y - 0.19), f"Part {PART[ch]}", size="footnotesize", color="muted")
    for a, b in ARROWS:
        dash = "dashed" if (a, b) in DASHED else "solid"
        if (a, b) == (2, 7):
            c.path([(GAP, Y[a]), (GAP, Y[b]), (X[b] - BW[b] / 2 - 0.05, Y[b])], width=0.6, dash=dash, arrow="->")
        elif (a, b) in BEND:
            pts = [(X[a] + BW[a] / 2 + 0.05, Y[a]), (X[b], Y[a]), (X[b], Y[b] + BH / 2 + 0.05)]
            c.path(pts, width=0.6, dash=dash, arrow="->")
        elif ROW[a] == ROW[b]:
            c.arrow((X[a] + BW[a] / 2 + 0.05, Y[a]), (X[b] - BW[b] / 2 - 0.05, Y[b]), width=0.6, dash=dash)
        else:
            c.arrow((X[a], Y[a] - BH / 2 - 0.05), (X[b], Y[b] + BH / 2 + 0.05), width=0.6, dash=dash)
