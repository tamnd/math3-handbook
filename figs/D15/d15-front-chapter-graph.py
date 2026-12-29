"""D15, front matter, fig:d15-chapter-graph. The twelve chapters of D15 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the uses of each
section from the table of docs/plan/96_d15.md, Section 4, and checks that the chapters they name, closed under
"uses", are the chapter uses of the plan. It checks that the uses form no cycle and draws only the arrows that do not
follow from a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also
checks the reading paths of the front matter section by section: each path contains every section that its sections
use. Last it checks the drawing: every arrow joins two boxes that are next to each other in a row or in a column, so
no arrow runs through a box and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "1 Minimum cuts", 2: "2 Balls and bins", 3: "3 Hashing", 4: "4 Fingerprints", 5: "5 Random walks",
          6: "6 Streams", 7: "7 Dimension", 8: "8 Local lemma", 9: "9 Markov chains", 10: "10 Counting",
          11: "11 Canonical paths", 12: "12 Permanent"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6, 7], "III": [8, 9], "IV": [10, 11, 12]}
COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4"}
PART = {n: p for p, chs in PARTS.items() for n in chs}
MILESTONE = {12}  # the chapter that has the milestone
# The chapters whose proofs each chapter uses, from the first table of docs/plan/96_d15.md, Section 4.
USES = {3: [2], 4: [1], 5: [1], 6: [2, 3], 7: [1, 2, 3], 8: [1, 5], 9: [1], 10: [1, 2, 9], 11: [1, 2, 9, 10],
        12: [1, 2, 9, 10, 11]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle: every use goes back


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
ALL = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in ALL and (m, b) in ALL for m in TITLES))
assert ARROWS == [(1, 4), (1, 5), (1, 7), (1, 9), (2, 3), (2, 10), (3, 6), (3, 7), (5, 8), (9, 10), (10, 11),
                  (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses, from the second table of Section 4. A section
# with an empty list has the line "none" there; the plan gives no line to the sections that prove nothing.
SECTIONS = {1: 8, 2: 8, 3: 8, 4: 8, 5: 9, 6: 8, 7: 8, 8: 8, 9: 9, 10: 8, 11: 9, 12: 8}
SEC_USES = {
    (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 2), (1, 3)], (1, 5): [(1, 4)], (1, 6): [(1, 3), (1, 4)],
    (1, 7): [(1, 4)],
    (2, 2): [], (2, 3): [], (2, 4): [(2, 2)], (2, 5): [(2, 4)], (2, 6): [], (2, 7): [(2, 2), (2, 4)],
    (3, 2): [], (3, 3): [(3, 2)], (3, 4): [(3, 2)], (3, 5): [(3, 4)], (3, 6): [(2, 6)], (3, 7): [(3, 6)],
    (4, 2): [(1, 3)], (4, 3): [(1, 3)], (4, 4): [(4, 3)], (4, 5): [(4, 4)], (4, 6): [], (4, 7): [(4, 5), (4, 6)],
    (5, 2): [], (5, 3): [(5, 2)], (5, 4): [(5, 2)], (5, 5): [(5, 2), (5, 4)], (5, 6): [(1, 3), (5, 2)],
    (5, 7): [(5, 3)], (5, 8): [(5, 4), (5, 5), (5, 7)],
    (6, 2): [], (6, 3): [(2, 3), (3, 2), (6, 2)], (6, 4): [(2, 3), (3, 2), (6, 2)], (6, 5): [(6, 2)],
    (6, 6): [(2, 3), (6, 2)], (6, 7): [(2, 3)],
    (7, 2): [], (7, 3): [(7, 2)], (7, 4): [(7, 2)], (7, 5): [(1, 3), (3, 2)], (7, 6): [(7, 5)], (7, 7): [(7, 5)],
    (8, 3): [], (8, 4): [(8, 3)], (8, 6): [], (8, 7): [(5, 8), (8, 6)],
    (9, 2): [], (9, 3): [(9, 2)], (9, 4): [(9, 2), (9, 3)], (9, 5): [(9, 2), (9, 3)], (9, 6): [(9, 2)],
    (9, 7): [(1, 2), (9, 2)],
    (10, 2): [], (10, 3): [(2, 3)], (10, 4): [(10, 2), (10, 3)], (10, 5): [(1, 3), (2, 3)], (10, 6): [(10, 2)],
    (10, 7): [(9, 4), (10, 3), (10, 4)],
    (11, 2): [], (11, 3): [(11, 2)], (11, 4): [(11, 3)], (11, 5): [(10, 3), (11, 4)], (11, 6): [(11, 3), (11, 4)],
    (11, 7): [(11, 6)], (11, 8): [(11, 6)],
    (12, 2): [(11, 4), (11, 6)], (12, 3): [(12, 2)], (12, 4): [(11, 3), (12, 2), (12, 3)], (12, 5): [(2, 2), (12, 3)],
    (12, 6): [(12, 4), (12, 5)], (12, 7): [(10, 3), (12, 6)],
}
NO_LINE = {(ch, 1) for ch in SECTIONS} | {(1, 8), (2, 8), (3, 8), (4, 8), (5, 9), (6, 8), (7, 8), (8, 2), (8, 5),
                                          (8, 8), (9, 8), (9, 9), (10, 8), (11, 9), (12, 8)}
assert all(u < x and x[1] <= SECTIONS[x[0]] and u[1] <= SECTIONS[u[0]] for x, us in SEC_USES.items() for u in us)
assert {(ch, s) for ch, n in SECTIONS.items() for s in range(1, n + 1)} - set(SEC_USES) == NO_LINE
assert not set(SEC_USES) & NO_LINE
# The chapters that the sections of a chapter name, closed under the uses, are the chapter uses of the plan.
DIRECT = {(u, x[0]) for x, us in SEC_USES.items() for u, _ in us if u != x[0]}
for ch in SECTIONS:
    assert {a for a, b in reach(DIRECT) if b == ch} == set(USES.get(ch, [])), ch


def sections(*parts):
    """The sections named by (chapter, section) pairs and by (chapter, first, last) ranges."""
    return {(p[0], s) for p in parts for s in range(p[1], p[-1] + 1)}


def chapters(*chs):
    """All sections of the chapters, the opening sections left out."""
    return {(ch, s) for ch in chs for s in range(2, SECTIONS[ch] + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((1, 2, 3), (2, 2, 3), (9, 2), (10, 2, 4), (11, 2, 4), (11, 6), (12, 2, 7)),
    "hashing and data": chapters(1, 2, 3, 6, 7),
    "walks and the local lemma": sections((1, 2, 3)) | chapters(5, 8),
    "sampling and counting": sections((1, 2, 3), (2, 2, 3)) | chapters(9, 10, 11, 12),
    "one semester": sections((1, 2, 5), (2, 2, 4), (2, 6, 7), (3, 2, 3), (3, 6), (4, 2, 4), (4, 6), (5, 2, 5),
                             (6, 2, 4), (7, 2), (7, 5), (9, 2, 4), (9, 7), (10, 2, 5)),
}
for name, path in PATHS.items():
    missing = {u for x in path for u in SEC_USES.get(x, [])} - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box, in five columns and four rows.
W, H = 4.6, 1.3
XS = [2.2, 7.25, 12.3, 17.35, 22.4]
YS = [1.0, 3.3, 5.6, 7.9]
AT = {5: (XS[1], YS[3]), 8: (XS[2], YS[3]),
      4: (XS[0], YS[2]), 1: (XS[1], YS[2]), 7: (XS[2], YS[2]), 3: (XS[3], YS[2]), 6: (XS[4], YS[2]),
      9: (XS[1], YS[1]), 10: (XS[2], YS[1]), 2: (XS[3], YS[1]),
      11: (XS[2], YS[0]), 12: (XS[3], YS[0])}
assert len(set(AT.values())) == len(TITLES) == len(AT)
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}

# Every arrow is straight, along a row or a column, from the edge of one box to the edge of the next, a gap away.
GAP = 0.1
ROUTE = {}
for a, b in ARROWS:
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:
        assert abs(XS.index(ax) - XS.index(bx)) == 1   # next columns, so no box lies between
        d = 1 if ax < bx else -1
        ROUTE[a, b] = (ax + d * (W / 2 + GAP), ay), (bx - d * (W / 2 + GAP), by)
    else:
        assert ax == bx and abs(YS.index(ay) - YS.index(by)) == 1   # next rows
        d = 1 if ay < by else -1
        ROUTE[a, b] = (ax, ay + d * (H / 2 + GAP)), (bx, by - d * (H / 2 + GAP))

ALT = ("Twelve boxes, one for each chapter of the book, with its number, a short title and its part. The boxes of "
       "each part share a color. They stand in four rows. The top row has 5 and 8. The second row has 4, 1, 7, 3 "
       "and 6 from left to right, with 1 below 5 and 7 below 8. The third row has 9, 10 and 2, below 1, 7 and 3. "
       "The bottom row has 11 and 12, below 10 and 2. The box of Chapter 12, which has the milestone, has a thick "
       "frame. From Chapter 1 arrows go left to 4, up to 5, right to 7 and down to 9. An arrow goes right from 5 to 8. "
       "From Chapter 3 arrows go left to 7 and right to 6. From Chapter 2 arrows go up to 3 and left to 10. An arrow "
       "goes right from 9 to 10, one goes down from 10 to 11, and one goes right from 11 to 12.")


@figure("d15-front-chapter-graph", size=(FULL, 2.4), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[PART[n]]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=1.8 if n in MILESTONE else 0.6, fill=tint(col, 0.88))
        x, y = AT[n]
        c.text((x, y + 0.27), TITLES[n], size="footnotesize")
        c.text((x, y - 0.27), f"Part {PART[n]}", size="footnotesize", color="muted")
    for p, q in ROUTE.values():
        c.arrow(p, q, width=0.6)
