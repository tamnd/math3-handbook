"""G16, front matter, fig:g16-chapter-graph. The twelve chapters of G16 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Linear algebra", 2: "Moser's method", 3: "Flows", 4: "Lagrangians", 5: "Moment maps", 6: "Reduction",
          7: "Convexity", 8: "Contact forms", 9: "Curves", 10: "Non-squeezing", 11: "Capacities", 12: "Fixed points"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6, 7], "III": [8, 9], "IV": [10, 11, 12]}
MILESTONE = {1, 2, 3, 10}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/83_g16.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3], 6: [1, 2, 3, 4, 5], 7: [1, 2, 5, 6], 8: [2, 3, 4, 6], 9: [1, 2],
        10: [1, 2, 3, 9], 11: [1, 2, 3, 8, 10], 12: [3, 4]}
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
assert ARROWS == [(1, 2), (2, 3), (2, 9), (3, 4), (3, 5), (3, 10), (4, 6), (4, 12), (5, 6), (6, 7), (6, 8), (8, 11),
                  (9, 10), (10, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use, from the table of
# docs/plan/83_g16.md, Section 4. Chapters 7 and 12 end with a Link section, and no section uses one.
SECTIONS = {1: 9, 2: 8, 3: 8, 4: 8, 5: 8, 6: 8, 7: 9, 8: 8, 9: 8, 10: 9, 11: 9, 12: 9}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 3)], (1, 5): [(1, 3), (1, 4)],
    (1, 6): [(1, 2), (1, 3), (1, 5)], (1, 7): [(1, 3)], (1, 8): [(1, 3), (1, 7)], (1, 9): [(1, 2), (1, 8)],
    (2, 1): [], (2, 2): [(1, 2), (1, 3), (1, 4)], (2, 3): [(2, 2)], (2, 4): [(2, 2)], (2, 5): [(2, 4)],
    (2, 6): [(2, 4)], (2, 7): [(1, 4), (2, 4), (2, 5)], (2, 8): [(2, 5)],
    (3, 1): [], (3, 2): [(2, 2)], (3, 3): [(2, 4), (3, 2)], (3, 4): [(3, 2), (3, 3)], (3, 5): [(2, 5), (3, 2)],
    (3, 6): [(3, 2)], (3, 7): [(3, 5)], (3, 8): [(1, 5), (3, 3)],
    (4, 1): [], (4, 2): [(1, 2), (2, 2)], (4, 3): [(4, 2)], (4, 4): [(1, 4), (2, 5), (2, 7), (4, 2), (4, 3)],
    (4, 5): [(3, 3), (4, 3), (4, 4)], (4, 6): [(4, 2), (4, 4)], (4, 7): [(2, 4), (4, 3)],
    (4, 8): [(1, 6), (3, 3), (4, 2), (4, 7)],
    (5, 1): [], (5, 2): [(2, 7), (3, 2)], (5, 3): [(1, 3), (2, 2), (5, 2)], (5, 4): [(3, 7), (5, 2)],
    (5, 5): [(5, 3), (5, 4)], (5, 6): [(5, 2), (5, 4)], (5, 7): [(3, 5), (5, 2), (5, 4), (5, 6)],
    (5, 8): [(1, 2), (2, 7), (5, 2), (5, 3), (5, 4), (5, 5)],
    (6, 1): [], (6, 2): [], (6, 3): [(1, 2), (2, 2), (3, 2), (3, 6), (4, 2), (6, 2)],
    (6, 4): [(1, 2), (5, 2), (5, 8), (6, 2)],
    (6, 5): [(2, 2), (2, 7), (5, 2), (5, 3), (5, 4), (6, 2), (6, 4)],
    (6, 6): [(5, 4), (6, 2), (6, 4), (6, 5)], (6, 7): [(2, 7), (6, 2), (6, 4), (6, 6)],
    (6, 8): [(2, 2), (5, 3), (6, 4)],
    (7, 1): [], (7, 2): [(1, 3), (1, 4), (2, 7), (5, 2), (5, 3), (5, 8)], (7, 3): [], (7, 4): [(7, 2), (7, 3)],
    (7, 5): [(5, 4), (5, 5), (7, 4)], (7, 6): [(5, 3), (6, 4), (7, 2), (7, 4)], (7, 7): [(7, 2), (7, 4), (7, 6)],
    (7, 8): [(6, 8), (7, 6), (7, 7)], (7, 9): [],
    (8, 1): [], (8, 2): [(3, 6)], (8, 3): [(2, 2), (3, 6), (6, 2), (8, 2)], (8, 4): [(2, 5), (8, 2)],
    (8, 5): [(2, 4), (8, 2), (8, 3)], (8, 6): [(2, 5), (2, 7), (4, 2), (4, 4), (8, 2), (8, 3)],
    (8, 7): [(8, 2), (8, 4), (8, 6)], (8, 8): [(8, 2), (8, 3), (8, 5)],
    (9, 1): [], (9, 2): [(1, 3), (1, 4), (1, 5), (2, 2)], (9, 3): [(2, 2), (2, 3), (9, 2)], (9, 4): [(2, 2), (9, 2)],
    (9, 5): [(9, 2), (9, 4)], (9, 6): [(2, 2), (9, 2), (9, 4)],
    (9, 7): [(2, 2), (9, 2), (9, 4), (9, 6)], (9, 8): [(9, 2), (9, 4), (9, 6), (9, 7)],
    (10, 1): [], (10, 2): [(2, 2)], (10, 3): [(9, 2), (9, 5), (9, 6), (9, 8), (10, 2)], (10, 4): [(3, 2), (10, 2)],
    (10, 5): [(10, 4)], (10, 6): [(1, 7), (2, 8), (10, 4), (10, 5)], (10, 7): [(10, 5), (10, 6)],
    (10, 8): [(10, 2), (10, 4), (10, 5), (10, 6), (10, 7)], (10, 9): [(10, 2)],
    (11, 1): [], (11, 2): [(1, 7), (1, 8), (10, 2)], (11, 3): [(3, 3), (10, 4), (11, 2)],
    (11, 4): [(3, 6), (8, 3), (11, 3)], (11, 5): [(1, 9), (2, 5), (11, 2)], (11, 6): [(3, 3)], (11, 7): [(3, 3),
    (10, 2), (11, 2), (11, 6)], (11, 8): [(11, 2)], (11, 9): [(11, 2), (11, 3)],
    (12, 1): [], (12, 2): [(3, 3), (4, 5)], (12, 3): [(3, 3), (3, 4), (12, 2)], (12, 4): [(12, 2), (12, 3)],
    (12, 5): [(12, 2), (12, 3), (12, 4)], (12, 6): [(12, 2), (12, 3), (12, 4), (12, 5)],
    (12, 7): [(12, 2), (12, 3), (12, 4), (12, 5)], (12, 8): [(12, 2)], (12, 9): [],
}
# The sections that name another section only to compare with it. A reading path need not hold the section that it
# names.
NAMED = {(1, 2): [(6, 4)], (1, 4): [(9, 2)], (1, 9): [(11, 5)], (2, 3): [(9, 3)], (2, 4): [(8, 4)], (2, 5): [(8, 4)],
         (3, 3): [(2, 8)], (3, 5): [(5, 7)], (3, 6): [(8, 8), (11, 4)], (3, 7): [(5, 4)], (4, 5): [(12, 4)],
         (8, 2): [(2, 7)], (8, 3): [(6, 6)], (8, 8): [(3, 6), (11, 4)], (9, 2): [(2, 3)], (9, 4): [(9, 3)],
         (9, 5): [(9, 3)], (9, 8): [(9, 5), (10, 3)],
         (10, 9): [(11, 8)], (11, 2): [(8, 8)], (11, 4): [(8, 8)], (11, 6): [(11, 3)], (12, 2): [(12, 3), (12, 4), (12, 5)],
         (12, 4): [(3, 1)], (12, 5): [(2, 4)], (12, 6): [(3, 1)], (12, 7): [(4, 6)], (12, 8): [(4, 7)]}
LINKS = {(7, 9), (12, 9)}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert not any(SEC_USES[x] for x in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use the chapters that the chapter uses. Section 1.2 fixes the words and letters of the
# whole book. The list has it only where a proof rests on it.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), c


def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((1, 2, 4), (1, 7, 8), (2, 2, 2), (2, 4, 5), (2, 8, 8), (3, 2, 2), (10, 2, 2), (10, 4, 8)),
    "Gromov's own proof": sections((1, 2, 5), (1, 7, 8), (2, 2, 2), (9, 2, 2), (9, 4, 8), (10, 2, 3)),
    "symmetry": sections((1, 2, 4), (2, 2, 2), (2, 4, 5), (2, 7, 7), (3, 2, 2), (3, 5, 5), (3, 7, 7), (4, 2, 3),
                          (5, 2, 8), (6, 2, 2), (6, 4, 8)),
    "toric manifolds": sections((1, 2, 4), (2, 2, 2), (2, 4, 5), (2, 7, 7), (3, 2, 3), (3, 5, 5), (3, 7, 7), (5, 2, 5),
                                 (5, 8, 8), (6, 2, 2), (6, 4, 4), (6, 8, 8), (7, 2, 8)),
    "contact geometry": sections((1, 2, 4), (2, 2, 2), (2, 4, 5), (2, 7, 7), (3, 2, 2), (3, 6, 6), (4, 2, 4),
                                  (6, 2, 2), (8, 2, 8)),
    "mechanics": sections((1, 2, 5), (2, 2, 2), (2, 4, 5), (2, 7, 7), (3, 2, 3), (3, 5, 8), (4, 2, 4), (5, 2, 5),
                           (5, 8, 8), (6, 2, 2), (6, 4, 5), (8, 2, 3), (8, 5, 5), (8, 8, 8)),
    "fixed points": sections((1, 2, 4), (2, 2, 2), (2, 4, 5), (2, 7, 7), (3, 2, 4), (4, 2, 5), (12, 2, 8)),
    "capacities": sections((1, 2, 4), (1, 7, 9), (2, 2, 2), (2, 4, 5), (2, 8, 8), (3, 2, 3), (3, 6, 6), (6, 2, 2),
                            (8, 2, 3), (10, 2, 2), (10, 4, 8), (11, 2, 9)),
    "one semester": sections((1, 2, 4), (1, 7, 8), (2, 2, 8), (3, 2, 7), (4, 2, 4), (5, 2, 5), (5, 8, 8),
                              (6, 2, 2), (6, 4, 5), (7, 2, 5), (8, 2, 5), (10, 2, 2), (10, 4, 8),
                              (11, 2, 2)),
    "G36": sections((1, 2, 8), (2, 2, 2), (2, 4, 5), (2, 7, 8), (3, 2, 4), (3, 6, 6), (4, 2, 5), (4, 7, 8), (6, 2, 2),
                     (8, 2, 3), (9, 2, 2), (9, 4, 4), (9, 6, 8), (10, 2, 2), (10, 4, 8), (11, 2, 2), (11, 6, 7),
                     (12, 2, 5), (12, 7, 8)),
    "G15": sections((1, 2, 5), (2, 2, 5), (2, 7, 7), (3, 2, 3), (3, 5, 5), (3, 7, 7), (4, 2, 3), (5, 2, 5), (5, 8, 8),
                     (6, 2, 2), (6, 4, 5), (6, 8, 8), (7, 2, 4), (7, 6, 8), (9, 2, 4), (9, 6, 6)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
    assert not path & LINKS and all(s > 1 for _, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are five columns and four rows.
# Part III has one column, in the middle below Part II.
W, H = 4.2, 1.0
XS = [2.25, 7.0, 12.15, 16.9, 22.05]
XM = (XS[2] + XS[3]) / 2
YS = [0.6, 2.2, 4.75, 6.35]
AT = {1: (XS[0], YS[3]), 2: (XS[0], YS[2]), 3: (XS[1], YS[2]), 4: (XS[1], YS[3]), 5: (XS[2], YS[2]), 6: (XS[2], YS[3]),
      7: (XS[3], YS[3]), 8: (XM, YS[1]), 9: (XM, YS[0]), 10: (XS[4], YS[0]), 11: (XS[4], YS[1]), 12: (XS[4], YS[3])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 4.0, 9.25, 7.85), "II": (9.9, 4.0, 19.15, 7.85), "III": (9.9, -0.15, 19.15, 3.35),
         "IV": (19.8, -0.15, 24.3, 7.85)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
GAP = 19.475                 # the place where the arrow from 3 to 10 goes down, between Parts III and IV
MID = 1.4                    # the height of the arrow from 3 to 10, between the boxes of 8 and 9
TOP = 8.15                   # the height of the arrow from 4 to 12, above the frames
IN8 = 15.6                   # where the arrow from 6 goes down to 8, to the right of the box of 5
IN12 = AT[12][0] + 1.2       # where the arrow from 4 comes into the box of 12, to the right of the label of Part IV
OUT6, LOW6 = AT[6][0] + 1.4, (YS[2] + YS[3]) / 2   # where the arrow from 6 to 8 leaves 6, and where it turns right
UP10, LOW10 = YS[0] + 0.22, YS[0] - 0.22           # where the arrows from 3 and 9 come into the box of 10
ROUTE = {(2, 9): [(AT[2][0], BOX[2][1] - g), (AT[2][0], YS[0]), (BOX[9][0] - g, YS[0])],
         (3, 10): [(AT[3][0], BOX[3][1] - g), (AT[3][0], MID), (GAP, MID), (GAP, UP10), (BOX[10][0] - g, UP10)],
         (4, 12): [(AT[4][0], BOX[4][3] + g), (AT[4][0], TOP), (IN12, TOP), (IN12, BOX[12][3] + g)],
         (6, 8): [(OUT6, BOX[6][1] - g), (OUT6, LOW6), (IN8, LOW6), (IN8, BOX[8][3] + g)],
         (9, 10): [(BOX[9][2] + g, LOW10), (BOX[10][0] - g, LOW10)]}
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
assert all(p[0] == q[0] or p[1] == q[1] for segs in SEGS.values() for p, q in segs)
assert not any(meets(p, q, BOX[n]) for segs in SEGS.values() for p, q in segs for n in BOX)   # no arrow meets a box
assert not any(cross(*s, *t) for e in SEGS for f in SEGS if e < f for s in SEGS[e] for t in SEGS[f])

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts. The boxes of Chapters 1, 2, 3 and 10, which have sections on the shortest path to "
       "the milestone, are shaded. Part I, at the top left, has Chapters 1 and 4 in its upper row and Chapters 2 and "
       "3 in its lower row. Part II, at the top in the middle, has Chapters 6 and 7 in its upper row and Chapter 5 in "
       "its lower row, on the left. Part III, below Part II, is a column with Chapter 8 above Chapter 9. Part IV, on "
       "the right, is a column with Chapters 12, 11 and 10 from top to bottom. An arrow goes down from 1 to 2, one "
       "goes right from 2 to 3, and one goes up from 3 to 4. Arrows go right from 3 to 5, from 4 to 6 and from 6 to "
       "7, and one goes up from 5 to 6. An arrow runs from 6 past the right side of 5 down to 8. An arrow from 2 "
       "runs down and right to 9. An arrow from 3 runs down and right, between the boxes of 8 and 9, to 10. An arrow "
       "from 4 runs above the frames to 12. Arrows go right from 8 to 11 and from 9 to 10, and one goes up from 10 "
       "to 11.")


@figure("g16-front-chapter-graph", size=(FULL, 2.5), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.4), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        core = n in MILESTONE
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else "white")
        c.text(AT[n], f"{n} {TITLES[n]}", size="footnotesize")
    for a, b in ARROWS:
        pts = ROUTE[a, b]
        if len(pts) == 2:
            c.arrow(*pts, width=0.6)
        else:
            c.polyline(pts, width=0.6, arrow="->")
