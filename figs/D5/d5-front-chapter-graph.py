"""D5, front matter, fig:d5-chapter-graph. The thirteen chapters of D5 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program computes the arrows
from the list of chapter uses below. It draws an arrow only when no path of other arrows already gives it, checks that
the uses form no cycle, and checks that each reading path of the front matter holds every chapter that it uses.
Examples that a chapter takes from another one, and that a reader can skip, are not uses.
"""

from mhb.figlib import FULL, figure, tint
from mhb.figlib.tikz import text_size

TITLES = {1: "1 Codes, channel", 2: "2 Linear codes", 3: "3 Hamming, Golay", 4: "4 Bounds", 5: "5 Finite fields",
          6: "6 Cyclic codes", 7: "7 RS and BCH", 8: "8 RS decoding", 9: "9 Reed-Muller", 10: "10 MacWilliams",
          11: "11 Designs", 12: "12 Expander codes", 13: "13 List decoding"}
PART = {c: "I" if c <= 4 else "II" if c <= 9 else "III" if c <= 11 else "IV" for c in TITLES}
# The chapters that each chapter uses, from the section plans of docs/plan/53_d5.md, Section 3.
USES = {1: [], 2: [1], 3: [2], 4: [2], 5: [], 6: [2, 5], 7: [4, 5, 6], 8: [5, 7], 9: [4], 10: [3, 4, 5], 11: [6, 10],
        12: [4], 13: [4, 7, 8]}


def closure(cs):
    """The chapters together with every chapter that they use, directly or through others."""
    out, todo = set(cs), list(cs)
    while todo:
        for u in USES[todo.pop()]:
            if u not in out:
                out.add(u)
                todo.append(u)
    return out


# No cycle: every use points back to an earlier chapter.
assert all(u < c for c, us in USES.items() for u in us)
# The reading paths of the front matter contain every chapter that they use.
PATHS = {"core": {1, 2, 3, 4}, "milestone": {1, 2, 4, 5, 6, 7, 8, 13}, "designs": {1, 2, 3, 4, 5, 6, 10, 11},
         "algorithms": {1, 2, 4, 5, 6, 7, 8, 12, 13}, "one semester": set(range(1, 9))}
assert all(closure(p) == p for p in PATHS.values())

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
assert ARROWS == [(1, 2), (2, 3), (2, 4), (2, 6), (3, 10), (4, 7), (4, 9), (4, 10), (4, 12), (5, 6), (5, 10),
                  (6, 7), (6, 11), (7, 8), (8, 13), (10, 11)]
assert all(reaches(ARROWS, a, b) for a, b in EDGES)   # every use is shown by a path of arrows

# The layout, in centimetres. Each box is wide enough for its title, and no arrow meets a box that is not its end.
ROW = {1: 0, 2: 1, 5: 1, 4: 2, 3: 3, 6: 3, 9: 4, 7: 4, 10: 5, 12: 5, 8: 5, 11: 6, 13: 6}
X = {1: 3.6, 2: 3.6, 5: 8.6, 4: 2.8, 3: 11.4, 6: 7.6, 9: 1.4, 7: 5.8, 10: 10.6, 12: 3.0, 8: 6.0, 11: 9.2, 13: 6.0}
BW = {c: 2.5 for c in TITLES} | {3: 2.7, 4: 2.1, 12: 2.75, 13: 2.75}
BH, STEP = 0.85, 1.25
Y = {c: -STEP * ROW[c] for c in TITLES}
ENDS = {(a, b): ((X[a], Y[a] - BH / 2 - 0.05), (X[b], Y[b] + BH / 2 + 0.05)) for a, b in ARROWS}
for r in range(7):
    row = sorted((X[c] - BW[c] / 2, X[c] + BW[c] / 2) for c in TITLES if ROW[c] == r)
    assert all(a[1] + 0.2 < b[0] for a, b in zip(row, row[1:]))
assert all(text_size(TITLES[c], "footnotesize")[0] + 0.1 < BW[c] for c in TITLES)
assert all(ROW[a] < ROW[b] for a, b in ARROWS)   # every arrow goes down
for e, (p, q) in ENDS.items():
    for t in (i / 200 for i in range(201)):
        x, y = p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])
        assert all(abs(x - X[c]) > BW[c] / 2 + 0.05 or abs(y - Y[c]) > BH / 2 for c in TITLES if c not in e), e

COLOUR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4"}

ALT = ("Thirteen boxes, one for each chapter, in seven rows with all arrows pointing down. Chapter 1 has an arrow to "
       "Chapter 2, and Chapter 2 has arrows to Chapters 3, 4 and 6. Chapter 5 has no arrow into it, and has arrows to "
       "Chapters 6 and 10. Chapter 4 has arrows to Chapters 7, 9, 10 and 12, and Chapter 3 has an arrow to Chapter 10. "
       "Chapter 6 has arrows to Chapters 7 and 11, and Chapter 10 has an arrow to Chapter 11. A chain of arrows leads "
       "from Chapter 7 to Chapter 8 and to Chapter 13 at the bottom. Each box names its part on a second line, and "
       "the boxes of each part share a color.")


@figure("d5-front-chapter-graph", size=(FULL, 3.4), alt=ALT)
def chapter_graph(c):
    for ch, title in TITLES.items():
        x, y, w, col = X[ch], Y[ch], BW[ch], COLOUR[PART[ch]]
        c.rounded_rect(x - w / 2, y - BH / 2, x + w / 2, y + BH / 2, 0.12, color=col, width=0.6,
                       fill=tint(col, 0.88))
        c.text((x, y + 0.19), title, size="footnotesize")
        c.text((x, y - 0.19), f"Part {PART[ch]}", size="footnotesize", color="muted")
    for p, q in ENDS.values():
        c.arrow(p, q, width=0.6)
