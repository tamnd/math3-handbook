"""C6, front matter, fig:c6-chapter-graph. The ten chapters of C6 and the arrows between them.

A solid arrow from one chapter to another says that the second chapter uses the first. The program computes the solid
arrows from the list of uses below. It draws an arrow only when no path of other solid arrows already gives it, checks
that the uses form no cycle, and checks that each reading path of the front matter holds every unit that it uses. Some
sections are units of their own. A dashed arrow is a use of single sections, or by single sections, that no path of
solid arrows gives. The text beside it names the sections that make the use or are used.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 LTI systems", 2: "2 Sampling", 3: "3 DFT and FFT", 4: "4 Filters", 5: "5 z-transform",
          6: "6 Time-frequency", 7: "7 Wavelets", 8: "8 Images", 9: "9 Sparsity", 10: "10 Sparse recovery"}
PART = {1: "I", 2: "I", 3: "I", 4: "II", 5: "II", 6: "III", 7: "III", 8: "III", 9: "IV", 10: "IV"}
# The units that each unit uses, from docs/plan/57_c6.md, Section 5. A number is a chapter without the sections that
# are units of their own, and a string is such a section. "5a" is Sections 5.1, 5.4 and 5.5, and "7b" is Sections
# 7.8 and 7.9. "10p" is Prony's method in Section 10.7, and "10i" is the phantom in Section 10.8.
USES = {"1.1": [], 1: ["1.1"], "1.7": [1], 2: [1], 3: [1, 2], "4.1": [1], "4.7": [1, 3], 4: [1, 3, "4.1", "4.7"],
        "5.2": [1], "5.3": [1, "4.1", "5.2"], "5a": [1, "4.1", "4.7", "5.2", "5.3"], "5.6": ["5a"], 5: ["5a", "5.6", 4],
        6: [1, 3], "6.6": [6], 7: [1, 2], "7.7": [7, "5.6"], "7b": [7, "7.7"],
        "8.6": [1, 2], "8.8": [1, 2, "8.6"], 8: [1, 2, 4, "4.7", "8.6", "8.8"],
        "9.1": ["1.1"], "9.2": [7, "9.1"], "9.3": [7, "1.7", "9.1"], "9.4": ["9.1"], "9.7": ["9.4"], "9.8": ["9.7"],
        9: ["9.4", "9.7"], 10: ["1.1", "9.1", "9.4", "9.7", "9.8"], "10p": [10, "5.3"], "10i": [10, "8.6", "8.8"]}
CHAPTER = {u: int(str(u).split(".")[0].rstrip("abip")) for u in USES}
WHOLE = [u for u in USES if isinstance(u, int)]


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


# No cycle: every use points to an earlier chapter, or stays inside its chapter, where no unit reaches itself.
assert all(CHAPTER[u] <= CHAPTER[c] for c, us in USES.items() for u in us)
assert all(c not in closure(us) for c, us in USES.items())
# The reading paths of the front matter contain every unit that they use.
CORE = chapters(1, 2, 3)
FILTERS = CORE | chapters(4, 5)
PATHS = {"core": CORE, "filters": FILTERS, "images": CORE | chapters(4, 8), "wavelets": FILTERS | chapters(6, 7),
         "milestone": {"1.1", "9.1", "9.4", "9.7", "9.8", 10},
         "one semester": chapters(1, 2, 3, 4) | {"5a", "5.2", "5.3", "5.6", 6, 7, "7.7"}}
assert all(closure(p) == p for p in PATHS.values())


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


# Solid: uses between whole chapters, without those that a path of other solid arrows gives.
SOLID = {(u, c) for c in WHOLE for u in USES[c] if isinstance(u, int)}
ARROWS = sorted(e for e in SOLID if not reaches(SOLID - {e}, *e))
assert ARROWS == [(1, 2), (2, 3), (2, 7), (3, 4), (3, 6), (4, 5), (4, 8)]
assert all(reaches(ARROWS, a, b) for a, b in SOLID)
# The uses of and by single sections that no path of solid arrows gives, for each pair of chapters.
SINGLE = {}
for unit, uses in USES.items():
    for u in uses:
        a, b = CHAPTER[u], CHAPTER[unit]
        if a != b and not reaches(ARROWS, a, b):
            SINGLE.setdefault((a, b), set()).add((str(u), str(unit)))
# Dashed, with the text beside each arrow. The uses of Sections 1.1 and 1.7 are in the caption and are not drawn.
DASHED = {(5, 7): "5.6 in 7.7", (7, 9): "7 in 9.2, 9.3", (9, 10): "9.1, 9.4, 9.7, 9.8 in 10",
          (5, 10): "5.3 in 10.7", (8, 10): "8.6, 8.8 in 10.8"}
assert SINGLE == {(5, 7): {("5.6", "7.7")}, (7, 9): {("7", "9.2"), ("7", "9.3")},
                  (9, 10): {(u, "10") for u in ("9.1", "9.4", "9.7", "9.8")}, (5, 10): {("5.3", "10p")},
                  (8, 10): {("8.6", "10i"), ("8.8", "10i")},
                  (1, 9): {("1.1", "9.1"), ("1.7", "9.3")}, (1, 10): {("1.1", "10")}}

# The layout, in centimeters.
XS = [1.6, 5.0, 8.4, 11.8]
COL = {1: 0, 2: 1, 3: 2, 6: 3, 7: 1, 4: 2, 8: 3, 9: 0, 5: 2, 10: 1}
ROW = {1: 0, 2: 0, 3: 0, 6: 0, 7: 1, 4: 1, 8: 1, 9: 2, 5: 2, 10: 3}
BW, BH, STEP = 2.9, 0.84, 1.5
X = {c: XS[COL[c]] for c in TITLES}
Y = {c: -STEP * ROW[c] for c in TITLES}
assert len({(ROW[c], COL[c]) for c in TITLES}) == len(TITLES)        # one box in each place
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW for c in TITLES)
GAP = 0.05
COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4"}


def route(a, b):
    """The corner points of the arrow from a to b."""
    if ROW[a] == ROW[b]:
        return [(X[a] + BW / 2 + GAP, Y[a]), (X[b] - BW / 2 - GAP, Y[b])]
    if COL[a] == COL[b]:
        return [(X[a], Y[a] - BH / 2 - GAP), (X[b], Y[b] + BH / 2 + GAP)]
    if (a, b) == (7, 9):        # left, then down
        return [(X[7] - BW / 2 - GAP, Y[7]), (X[9], Y[7]), (X[9], Y[9] + BH / 2 + GAP)]
    if (a, b) == (5, 7):        # left, then up
        return [(X[5] - BW / 2 - GAP, Y[5]), (X[7], Y[5]), (X[7], Y[7] - BH / 2 - GAP)]
    if (a, b) == (9, 10):       # down, then right
        return [(X[9], Y[9] - BH / 2 - GAP), (X[9], Y[10]), (X[10] - BW / 2 - GAP, Y[10])]
    y = Y[10] + (0.2 if a == 5 else -0.2)       # down from Chapter 5 or 8, then left; the arrows arrive apart
    return [(X[a], Y[a] - BH / 2 - GAP), (X[a], y), (X[10] + BW / 2 + GAP, y)]


# No arrow passes through a box that it does not join.
for (a, b) in ARROWS + list(DASHED):
    pts = route(a, b)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for c in TITLES:
            if c not in (a, b):
                assert (max(x0, x1) < X[c] - BW / 2 or min(x0, x1) > X[c] + BW / 2
                        or max(y0, y1) < Y[c] - BH / 2 or min(y0, y1) > Y[c] + BH / 2), (a, b, c)

# The middle of the text beside each dashed arrow.
PLACE = {(5, 7): ((X[7] + X[5] - BW / 2) / 2, Y[5] + 0.2), (7, 9): (X[9], Y[7] + 0.2),
         (9, 10): (X[9] + 0.25, Y[10] - 0.24), (5, 10): ((X[10] + BW / 2 + X[5]) / 2, Y[10] + 0.4),
         (8, 10): ((X[5] + X[8]) / 2, Y[10] - 0.4)}

ALT = ("Ten boxes, one for each chapter, and arrows between them. Solid arrows lead from Chapter 1 to 2, from 2 to 3 "
       "and 7, from 3 to 4 and 6, and from 4 to 5 and 8. Dashed arrows with numbers of sections lead from 5 to 7, "
       "from 7 to 9, and from 5, 8 and 9 to 10. Each box names its part, and the boxes of each part share a color.")


@figure("c6-front-chapter-graph", size=(FULL, 2.85), alt=ALT)
def chapter_graph(c):
    for ch, title in TITLES.items():
        x, y, col = X[ch], Y[ch], COLOR[PART[ch]]
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.12, color=col, width=0.6,
                       fill=tint(col, 0.88))
        c.text((x, y + 0.19), title, size="footnotesize")
        c.text((x, y - 0.19), f"Part {PART[ch]}", size="footnotesize", color="muted")
    for a, b in ARROWS:
        c.path(route(a, b), width=0.6, arrow="->")
    for e, name in DASHED.items():
        c.path(route(*e), width=0.6, dash="dashed", arrow="->")
        c.text(PLACE[e], name, size="footnotesize", color="muted")
