"""G12, front matter, fig:g12-chapter-graph. The twelve chapters of G12 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses of the
chapters from the uses of their sections below, and it draws only the arrows that do not follow from a chain of others
(the transitive reduction). It checks that the drawn arrows give back every use. It also checks the reading paths of
the front matter section by section: each path contains every section that its sections use. Last it checks the
drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Lie groups", 2: "Exponential", 3: "Subgroups", 4: "Correspondence", 5: "Haar measure",
          6: "SU(2), SO(3)", 7: "Peter-Weyl", 8: "Maximal tori", 9: "Weyl formulas", 10: "Classification",
          11: "Noncompact", 12: "Lattices"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6, 7], "III": [8, 9, 10], "IV": [11, 12]}
MILESTONE = set(range(1, 11))   # the chapters that hold the proof of the milestone
# The chapters that each chapter uses, from docs/plan/67_g12.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3], 6: [1, 2, 4, 5], 7: [1, 2, 3, 5, 6], 8: [1, 2, 3, 4, 5, 6],
        9: [5, 7, 8], 10: [1, 3, 4, 5, 8, 9], 11: [1, 2, 3, 4, 5, 8, 10], 12: [1, 2, 3, 5]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle: every use goes back


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
FULL_REACH = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in FULL_REACH and (m, b) in FULL_REACH for m in TITLES))
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 5), (4, 6), (5, 6), (5, 12), (6, 7), (6, 8), (7, 9), (8, 9), (9, 10),
                  (10, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it. The sections of LINKS are the Link sections, and no section names them.
SECTIONS = {1: 8, 2: 8, 3: 9, 4: 9, 5: 8, 6: 10, 7: 9, 8: 9, 9: 9, 10: 9, 11: 10, 12: 10}
SEC_USES = {
    (1, 4): [(1, 2)], (1, 6): [(1, 3), (1, 4), (1, 5)], (1, 7): [(1, 2), (1, 6)], (1, 8): [(1, 2), (1, 6)],
    (2, 1): [(1, 1)], (2, 2): [(1, 3), (1, 6)], (2, 3): [(1, 6), (2, 2)], (2, 4): [(2, 1), (2, 3)], (2, 5): [(2, 3), (2, 4)],
    (2, 8): [(2, 4)],
    (3, 1): [(2, 2)], (3, 2): [(3, 1), (1, 6), (2, 4), (2, 5)], (3, 4): [(3, 2), (1, 4)], (3, 5): [(3, 4), (1, 2)],
    (3, 6): [(3, 4), (3, 5), (1, 3)], (3, 7): [(3, 6), (1, 2)], (3, 8): [(3, 2), (1, 2)], (3, 9): [(3, 5), (3, 8)],
    (4, 1): [(1, 2), (1, 4)], (4, 2): [(4, 1), (3, 3)], (4, 3): [(4, 1), (1, 3), (1, 4), (3, 7)],
    (4, 4): [(4, 2), (4, 3), (1, 4), (3, 7), (3, 8)], (4, 5): [(4, 4), (1, 5), (1, 6), (3, 4)],
    (4, 6): [(4, 3), (4, 4), (3, 7), (3, 8), (1, 2)],
    (4, 7): [(4, 4), (3, 8), (1, 7), (2, 6)], (4, 8): [(4, 4), (1, 7), (2, 6), (3, 7), (3, 8)], (4, 9): [(4, 3), (4, 6), (3, 8)],
    (5, 2): [(5, 1), (1, 6)], (5, 3): [(5, 2), (1, 5), (1, 6)], (5, 4): [(5, 2), (5, 3), (2, 3), (1, 2)],
    (5, 5): [(5, 3), (3, 4), (3, 6)], (5, 6): [(5, 2), (5, 3), (3, 2), (1, 6), (2, 6)], (5, 7): [(5, 2), (5, 5), (3, 5)],
    (5, 8): [(5, 4), (5, 7)],
    (6, 2): [(6, 1), (5, 6)], (6, 3): [(6, 2), (4, 4), (4, 8), (1, 7), (2, 6)], (6, 4): [(6, 3), (5, 4)],
    (6, 5): [(6, 3), (6, 4)],
    (6, 6): [(6, 1), (6, 3), (6, 4)], (6, 7): [(6, 3), (6, 6)], (6, 8): [(6, 4), (6, 5)], (6, 9): [(6, 5), (6, 7)],
    (6, 10): [(6, 4), (6, 6)],
    (7, 1): [(5, 1)], (7, 2): [(6, 2), (5, 6)], (7, 3): [(7, 2), (5, 2)], (7, 4): [(7, 2), (7, 3)],
    (7, 5): [(7, 4), (3, 2), (2, 7), (1, 4)], (7, 6): [(7, 2), (7, 4), (5, 6)], (7, 7): [(7, 4)],
    (7, 8): [(7, 6), (7, 7), (6, 6), (6, 7), (5, 5), (3, 6)], (7, 9): [(7, 1), (7, 6), (6, 4)],
    (8, 1): [(1, 2)], (8, 2): [(8, 1), (2, 2), (2, 6), (3, 2), (3, 4), (5, 2)], (8, 3): [(8, 2), (1, 6), (5, 6)],
    (8, 4): [(8, 3), (5, 6), (3, 4), (1, 6)], (8, 6): [(8, 4), (5, 6), (1, 7), (4, 4), (6, 2), (6, 3)],
    (8, 7): [(8, 5), (8, 6)], (8, 8): [(8, 7), (1, 2)], (8, 9): [(8, 5), (8, 6)],
    (9, 1): [(5, 1), (8, 7)], (9, 2): [(9, 1), (8, 4), (8, 6), (8, 8), (5, 5)], (9, 3): [(9, 2), (8, 6), (8, 7)],
    (9, 4): [(9, 2), (9, 3), (7, 2)], (9, 5): [(9, 4), (7, 6)], (9, 6): [(9, 4)], (9, 7): [(9, 5), (9, 6), (8, 8)],
    (9, 8): [(9, 5), (9, 6), (7, 8)], (9, 9): [(9, 6), (9, 7)],
    (10, 1): [(4, 5), (4, 6), (8, 6), (9, 3)], (10, 2): [(10, 1), (9, 3), (8, 5), (5, 6), (4, 3)],
    (10, 3): [(10, 2), (9, 3), (9, 5), (8, 6), (4, 4), (4, 6)], (10, 4): [(5, 6), (1, 7)],
    (10, 5): [(10, 3), (9, 3), (8, 8)], (10, 6): [(10, 2), (10, 3), (10, 4), (10, 5), (8, 7), (4, 4)],
    (10, 7): [(10, 6), (8, 8), (4, 6)], (10, 8): [(10, 7), (3, 5), (3, 6), (3, 7)], (10, 9): [(10, 3), (10, 5), (10, 6), (10, 8)],
    (11, 1): [(3, 8)], (11, 2): [(11, 1), (10, 4), (5, 6), (1, 7)], (11, 3): [(11, 2), (4, 2), (4, 3), (4, 4), (3, 8), (2, 3)],
    (11, 4): [(11, 3), (8, 5)],
    (11, 5): [(11, 4), (3, 2), (2, 4)], (11, 6): [(11, 5), (5, 3), (5, 4), (5, 5)], (11, 7): [(11, 5), (3, 5)],
    (11, 8): [(11, 4), (5, 6), (1, 2), (2, 6)], (11, 9): [(11, 4), (11, 5), (11, 7)],
    (11, 10): [(11, 3), (11, 4), (11, 5), (11, 6)],
    (12, 1): [(5, 5)], (12, 2): [(12, 1), (5, 3), (5, 4), (5, 5), (1, 5)], (12, 3): [(12, 2), (2, 2)],
    (12, 4): [(12, 3), (2, 2)], (12, 6): [(12, 4), (5, 5)], (12, 7): [(12, 5), (3, 5)], (12, 8): [(12, 5)],
    (12, 9): [(12, 5), (12, 6)], (12, 10): [(12, 7)],
}
LINKS = {(6, 10), (11, 10), (12, 10)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(s == SECTIONS[c] for c, s in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


# Of Chapters 6 to 10, Chapter 11 uses only Sections 8.5 and 10.4. These need Sections 8.1 to 8.5 and none of Chapters
# 6, 7 and 9. Chapter 12 uses nothing of Chapters 6 to 11.
assert {x for y in SEC_USES if y[0] == 11 for x in SEC_USES[y] if 6 <= x[0] <= 10} == {(8, 5), (10, 4)}
assert max(USES[12]) == 5
assert all(x[0] < 6 or x[0] == 8 and x[1] < 6 for y in [(8, 1), (8, 2), (8, 3), (8, 4), (8, 5), (10, 4)]
           for x in SEC_USES.get(y, []))

# The sections of a chapter use exactly the chapters that the chapter uses.
for c in SECTIONS:
    assert {u for s in range(1, SECTIONS[c] + 1) for u, _ in sec_uses(c, s)} - {c} == set(USES.get(c, [])), c


def sections(*parts):
    """The sections named by whole chapters and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        out |= chapter(p) if isinstance(p, int) else {(p[0], s) for s in range(p[1], p[2] + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((1, 1, 7), (2, 1, 6), (3, 1, 8), (4, 1, 6), (4, 8, 8), (5, 1, 3), (5, 5, 6), (6, 1, 3),
                          (7, 1, 4), (7, 6, 6), (8, 1, 8), (9, 1, 6), (10, 1, 7)),
    "compact groups": sections((1, 1, 7), (2, 1, 7), (3, 1, 8), (4, 1, 4), (4, 8, 8), (5, 1, 4), (5, 6, 6), (6, 1, 4),
                               (7, 1, 6), (7, 9, 9)),
    "N26": sections((1, 1, 7), (2, 1, 6), (3, 1, 8), (4, 1, 4), (4, 8, 8), (5, 1, 6), (6, 1, 4), (6, 6, 7), (7, 1, 4),
                    (7, 6, 8), (8, 1, 5), (10, 4, 4), (11, 1, 6)),
    "X8 and G30": sections((1, 1, 7), (2, 1, 6), (3, 1, 8), (4, 1, 4), (5, 1, 6), (8, 1, 5),
                           (10, 4, 4), (11, 1, 7), (12, 1, 8)),
    "T11": sections(1, 2, 3, 4, 5, 6, 7, (8, 1, 5), (10, 4, 4), 11, 12),
    "C16": sections(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, (11, 1, 4), (11, 8, 8)),
    "N42": sections((1, 1, 6), (2, 1, 5), (3, 1, 2), (3, 4, 6), (5, 1, 3), (5, 5, 5)),
    "one semester": sections((1, 1, 8), (2, 1, 6), (3, 1, 8), (4, 1, 4), (4, 8, 8), (5, 1, 6), (6, 1, 4), (7, 1, 4),
                             (7, 6, 6), (8, 1, 8), (9, 1, 6)),
    "Chapters 1 to 5, then Part IV": sections(1, 2, 3, 4, 5, (8, 1, 5), (10, 4, 4), 11, 12),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Parts I and II are the two upper rows,
# Part III has the two lower rows on the right, and Part IV the lowest row on the left. The arrows go up from Chapter 3
# to Chapter 4 and from Chapter 5 to Chapter 6, so that Chapter 5 has a free way down to Chapter 12.
W, H = 5.0, 1.0
XS = [2.75, 8.9, 15.0, 20.4]
YS = [0.8, 3.6, 6.8, 8.6]
AT = {1: (XS[0], YS[3]), 2: (XS[0], YS[2]), 3: (XS[1], YS[2]), 4: (XS[1], YS[3]), 5: (XS[2], YS[2]),
      6: (XS[3], YS[3]), 7: (XS[3], YS[2]), 8: (XS[3], YS[1]), 9: (XS[2], YS[1]), 10: (XS[2], YS[0]),
      11: (XS[1], YS[0]), 12: (XS[0], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 5.9, 11.65, 10.0), "II": (12.3, 5.9, 23.5, 10.0), "III": (12.3, -0.1, 23.5, 5.0),
         "IV": (0.0, -0.1, 11.65, 2.2)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LOW = 5.45                                            # the free height between Part III and the two upper rows
SIDE = 23.2                                           # the free column on the right of Chapters 6 and 7
SHIFT = 0.25                                          # how far the two arrows into Chapter 6 are from its middle
X5, X7, X9 = AT[5][0] - 1.4, AT[7][0], AT[9][0]
X8, X12 = AT[8][0] + 1.5, AT[12][0] + 1.0
ROUTE = {(4, 6): [(BOX[4][2] + g, YS[3] + SHIFT), (BOX[6][0] - g, YS[3] + SHIFT)],
         (5, 6): [(AT[5][0], BOX[5][3] + g), (AT[5][0], YS[3] - SHIFT), (BOX[6][0] - g, YS[3] - SHIFT)],
         (5, 12): [(X5, BOX[5][1] - g), (X5, LOW), (X12, LOW), (X12, BOX[12][3] + g)],
         (6, 8): [(BOX[6][2] + g, YS[3]), (SIDE, YS[3]), (SIDE, LOW), (X8, LOW), (X8, BOX[8][3] + g)],
         (7, 9): [(X7, BOX[7][1] - g), (X7, LOW), (X9, LOW), (X9, BOX[9][3] + g)]}
for a, b in ARROWS:
    if (a, b) in ROUTE:
        continue
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:   # along a row
        d = 1 if ax < bx else -1
        ROUTE[a, b] = [(ax + d * (W / 2 + g), ay), (bx - d * (W / 2 + g), by)]
    else:          # along a column
        assert ax == bx, (a, b)
        d = 1 if ay < by else -1
        ROUTE[a, b] = [(ax, ay + d * (H / 2 + g)), (bx, by - d * (H / 2 + g))]


def meets(p, q, box):
    """Whether the segment from p to q, horizontal or vertical, meets the box."""
    (x0, y0), (x1, y1) = p, q
    return (min(x0, x1) <= box[2] and box[0] <= max(x0, x1) and min(y0, y1) <= box[3] and box[1] <= max(y0, y1))


def cross(p, q, r, s):
    """Whether a horizontal and a vertical segment cross."""
    if p[1] != q[1]:
        p, q, r, s = r, s, p, q
    return (p[1] == q[1] and r[0] == s[0] and min(p[0], q[0]) < r[0] < max(p[0], q[0])
            and min(r[1], s[1]) < p[1] < max(r[1], s[1]))


SEGS = {e: list(zip(pts, pts[1:])) for e, pts in ROUTE.items()}
assert set(SEGS) == set(ARROWS)
assert all(p[0] == q[0] or p[1] == q[1] for segs in SEGS.values() for p, q in segs)
assert not any(meets(p, q, BOX[n]) for segs in SEGS.values() for p, q in segs for n in BOX)   # no arrow meets a box
assert not any(cross(*s, *t) for e in SEGS for f in SEGS if e < f for s in SEGS[e] for t in SEGS[f])

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts. The boxes of Chapters 1 to 10, which hold the proof of the milestone, are shaded. "
       "Part I is at the top left. It has Chapter 1 above Chapter 2 on the left and Chapter 4 above Chapter 3 on the "
       "right. Arrows go down from 1 to 2, right from 2 to 3, and up from 3 to 4. Part II is at the top right. It has "
       "Chapter 5 at the lower left, Chapter 6 at the upper right and Chapter 7 below 6. Arrows go right from 3 to 5 "
       "and from 4 to 6, up and right from 5 to 6, and down from 6 to 7. Part III is at the bottom right, with Chapter "
       "8 to the right of Chapter 9 and Chapter 10 below 9. An arrow goes from 6 around Chapter 7 down to 8, and one "
       "goes from 7 down and left to 9. Arrows go left from 8 to 9 and down from 9 to 10. Part IV is at the bottom "
       "left, with Chapter 12 to the left of Chapter 11. An arrow goes left from 10 to 11, and one goes from 5 down "
       "and far left to 12. No arrow joins 11 and 12.")


@figure("g12-front-chapter-graph", size=(FULL, 2.75), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.4), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        core = n in MILESTONE
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else "white")
        c.text(AT[n], f"{n} {TITLES[n]}")
    for a, b in ARROWS:
        pts = ROUTE[a, b]
        if len(pts) == 2:
            c.arrow(*pts, width=0.6)
        else:
            c.polyline(pts, width=0.6, arrow="->")
