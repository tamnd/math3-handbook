"""P6, front matter, fig:p6-chapter-graph. The twelve chapters of P6 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Quadratic variation", 2: "Itô integral", 3: "Itô's formula", 4: "Lévy and BDG",
          5: "Strong solutions", 6: "Weak solutions", 7: "Girsanov", 8: "Representation", 9: "Local time",
          10: "Control and HJB", 11: "Black-Scholes", 12: "Feynman-Kac"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6], "III": [7, 8, 9], "IV": [10, 11, 12]}
MILESTONE = {1, 2, 3, 5, 12}   # the chapters that lead to the milestone
# The chapters that each chapter uses, from docs/plan/77_p6.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [2, 3, 4], 6: [1, 2, 3, 4, 5], 7: [1, 2, 3, 4, 5, 6], 8: [2, 3],
        9: [1, 2, 3, 4, 6], 10: [2, 3, 5], 11: [1, 2, 3, 5, 7, 8], 12: [2, 3, 5, 6]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 8), (4, 5), (5, 6), (5, 10), (6, 7), (6, 9), (6, 12), (7, 11), (8, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use. The last sections of
# Chapters 5, 7, 10, 11 and 12 are the Link sections, and no section names them.
SECTIONS = {1: 8, 2: 7, 3: 7, 4: 6, 5: 10, 6: 8, 7: 8, 8: 6, 9: 8, 10: 9, 11: 8, 12: 9}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 2), (1, 3)], (1, 5): [(1, 2), (1, 4)],
    (1, 6): [(1, 4)], (1, 7): [(1, 3), (1, 5)], (1, 8): [(1, 4)],
    (2, 1): [], (2, 2): [(1, 4), (1, 6)], (2, 3): [(2, 2), (1, 5), (1, 6)], (2, 4): [(2, 3)],
    (2, 5): [(2, 4), (1, 7)], (2, 6): [(2, 3)], (2, 7): [(2, 5)],
    (3, 1): [(2, 5)], (3, 2): [(2, 5)], (3, 3): [(3, 2), (1, 7)], (3, 4): [(3, 3)], (3, 5): [(3, 3)],
    (3, 6): [(3, 4), (1, 3), (3, 5)], (3, 7): [(3, 3), (2, 3)],
    (4, 1): [(1, 6), (2, 3), (2, 4)], (4, 2): [(3, 3), (3, 5), (1, 3), (1, 4)],
    (4, 3): [(4, 2), (2, 4), (1, 3), (1, 4), (1, 6)], (4, 4): [(4, 2), (3, 4), (3, 3), (2, 4), (1, 3)],
    (4, 5): [(3, 3), (2, 4), (1, 6)], (4, 6): [(4, 5), (1, 3), (1, 6)],
    (5, 1): [(3, 5)], (5, 2): [(2, 5)], (5, 3): [(5, 2), (2, 3), (2, 4)], (5, 4): [(5, 3), (2, 4), (4, 5)],
    (5, 5): [(5, 2), (5, 3), (5, 4), (2, 5)], (5, 6): [(5, 1), (5, 3), (2, 6), (3, 2), (3, 5)],
    (5, 7): [(5, 2), (5, 3), (2, 3), (3, 3), (3, 4)], (5, 8): [(5, 2), (5, 3), (3, 3), (3, 6)],
    (5, 9): [(5, 1), (5, 3)], (5, 10): [(5, 9)],
    (6, 1): [(2, 4), (4, 2)], (6, 2): [(5, 2), (1, 4)], (6, 3): [(6, 2), (2, 3), (5, 2)],
    (6, 4): [(6, 2), (4, 2), (3, 3), (2, 4), (1, 6), (3, 2), (1, 3)],
    (6, 5): [(6, 4), (4, 5), (5, 9), (5, 8), (6, 3)], (6, 6): [(6, 4), (3, 4), (1, 6), (5, 6), (6, 3)],
    (6, 7): [(6, 6), (6, 5), (5, 5), (6, 4)], (6, 8): [(6, 3), (6, 2), (4, 2), (1, 4), (2, 4), (6, 1)],
    (7, 1): [], (7, 2): [(2, 4), (3, 3), (1, 3)],
    (7, 3): [(3, 5), (1, 3), (3, 2), (2, 4), (1, 7), (1, 5), (2, 5), (4, 2), (7, 2)], (7, 4): [(3, 5), (3, 6), (1, 3)],
    (7, 5): [(2, 6), (7, 3), (7, 4), (5, 6)],
    (7, 6): [(6, 2), (6, 4), (1, 6), (2, 5), (3, 3), (4, 2), (7, 3), (7, 4), (6, 3)],
    (7, 7): [(7, 3), (3, 5)], (7, 8): [(7, 3)],
    (8, 1): [(3, 4), (2, 3)], (8, 2): [(8, 1), (3, 5), (2, 3), (2, 4)],
    (8, 3): [(8, 2), (8, 1), (2, 4), (2, 5), (3, 4)], (8, 4): [(8, 2), (8, 1), (2, 4), (3, 4)],
    (8, 5): [(8, 3), (8, 2), (8, 1), (3, 4)], (8, 6): [(8, 3), (8, 2)],
    (9, 1): [(2, 3), (3, 3)], (9, 2): [(9, 1), (1, 7), (2, 3), (2, 5)], (9, 3): [(9, 2), (2, 3), (2, 5)],
    (9, 4): [(9, 3), (1, 4), (3, 3)], (9, 5): [(9, 2), (9, 3), (9, 4), (4, 2), (4, 5)],
    (9, 6): [(9, 2), (4, 2), (3, 3)], (9, 7): [(9, 2), (9, 5), (6, 1), (6, 8), (2, 4), (4, 2)],
    (9, 8): [(9, 2), (9, 4), (9, 5), (9, 6), (3, 6), (2, 3)],
    (10, 1): [(5, 6)], (10, 2): [(10, 1), (5, 3), (5, 4), (2, 3)], (10, 3): [(10, 2), (3, 4), (2, 3)],
    (10, 4): [(10, 2), (10, 3), (3, 4), (2, 3), (2, 4)], (10, 5): [(10, 2), (10, 3), (10, 4), (5, 3), (3, 4), (2, 3)],
    (10, 6): [(10, 1), (10, 2), (10, 3), (10, 4), (3, 5)],
    (10, 7): [(5, 3), (5, 6), (3, 3), (3, 2), (2, 3), (2, 4), (2, 5)], (10, 8): [(10, 3)], (10, 9): [(10, 3), (10, 8)],
    (11, 1): [(5, 6)], (11, 2): [(5, 6), (2, 5), (2, 4), (3, 2), (8, 2)],
    (11, 3): [(11, 2), (7, 3), (1, 3), (1, 4), (2, 4), (3, 5)],
    (11, 4): [(11, 3), (11, 2), (8, 3), (7, 2), (1, 3), (1, 4), (2, 4), (3, 2), (8, 2)],
    (11, 5): [(11, 4), (11, 3), (11, 2), (11, 1), (3, 4), (3, 5), (1, 3), (8, 3)], (11, 6): [(11, 5), (11, 2), (3, 4)],
    (11, 7): [(11, 5), (11, 6), (11, 3), (11, 2)], (11, 8): [(11, 3), (11, 2)],
    (12, 1): [], (12, 2): [(5, 2), (5, 3), (2, 3), (3, 4)], (12, 3): [(12, 2)],
    (12, 4): [(12, 2), (12, 3), (2, 3), (3, 2), (3, 4), (5, 3)], (12, 5): [(12, 1), (2, 3), (3, 2), (3, 3)],
    (12, 6): [(12, 2)], (12, 7): [(12, 2), (12, 3), (2, 3), (3, 3), (5, 3), (5, 4), (5, 5)],
    (12, 8): [(12, 2), (12, 3), (12, 7), (3, 4), (5, 4), (5, 7), (6, 2)], (12, 9): [(12, 4)],
}
# The sections that name another section only to compare with it, or to point ahead to it. A reader needs only the
# statement, so a reading path need not hold the section that it names.
NAMED = {(1, 3): [(3, 6)], (2, 1): [(2, 7)], (3, 6): [(4, 2)], (4, 2): [(1, 8)], (5, 3): [(5, 9)],
         (6, 1): [(6, 2), (6, 8), (9, 7)], (6, 3): [(5, 8)], (6, 8): [(9, 7)], (7, 1): [(7, 3)],
         (7, 3): [(7, 1)], (7, 5): [(7, 1)], (7, 6): [(6, 5), (6, 8)], (7, 7): [(7, 1)], (8, 6): [(9, 7)],
         (9, 1): [(9, 2)], (9, 2): [(9, 5)], (9, 3): [(9, 4), (9, 5)], (9, 4): [(9, 5)], (10, 1): [(10, 6)],
         (10, 3): [(10, 4), (10, 5), (10, 6), (10, 7), (10, 8)],
         (11, 1): [(11, 5)], (11, 5): [(12, 4)], (12, 2): [(5, 1), (5, 6), (5, 7)],
         (12, 3): [(5, 4), (5, 5), (5, 6)], (12, 4): [(7, 5)], (12, 7): [(5, 6), (6, 4), (6, 7)], (12, 8): [(5, 6)]}
LINKS = {(5, 10), (7, 8), (10, 9), (11, 8), (12, 9)}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(s == SECTIONS[c] for c, s in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use exactly the chapters that the chapter uses.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), c


def sections(*parts):
    """The sections named by whole chapters and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        out |= chapter(p) if isinstance(p, int) else {(p[0], s) for s in range(p[1], p[2] + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((1, 2, 7), (2, 2, 5), (3, 2, 4), (5, 2, 3), (12, 2, 4)),
    "one semester": sections(1, 2, 3, (4, 1, 5), (5, 1, 6), (7, 1, 4), (8, 1, 3), (12, 1, 4)),
    "C22": sections((1, 1, 7), 2, 3, (4, 1, 2), (4, 5, 5), (5, 1, 6), (7, 1, 4), (7, 7, 7), (8, 1, 3), (10, 1, 7), 11),
    "P11": sections((1, 2, 7), (2, 2, 6), 3, (4, 2, 2), (4, 5, 5), (5, 1, 9), 6, 12),
    "P12": sections((1, 2, 7), (2, 2, 5), (3, 2, 6), (4, 1, 5), (5, 2, 2), (6, 1, 3), (6, 8, 8), 9),
    "N35": sections((1, 2, 7), (2, 2, 6), (3, 2, 5), (4, 5, 5), (5, 1, 4), (5, 6, 6), 10, (12, 2, 4)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
# The milestone path needs two sections of Chapter 5 and nothing of Chapter 4.
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is a column of four boxes on the
# left. Part II has two boxes at the bottom of the second column, Part III three boxes at the top of the third, and
# Part IV three boxes at the bottom of the fourth.
W, H = 5.7, 1.0
XS = [2.95, 9.55, 15.95, 22.35]
YS = [0.8, 2.7, 4.6, 6.5]
AT = {1: (XS[0], YS[3]), 2: (XS[0], YS[2]), 3: (XS[0], YS[1]), 4: (XS[0], YS[0]),
      5: (XS[1], YS[0]), 6: (XS[1], YS[1]),
      7: (XS[2], YS[1]), 9: (XS[2], YS[2]), 8: (XS[2], YS[3]),
      10: (XS[3], YS[0]), 12: (XS[3], YS[1]), 11: (XS[3], YS[2])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
M = W / 2 + 0.1                      # half the width of a part frame
FRAME = {"I": (XS[0] - M, -0.65, XS[0] + M, 8.0), "II": (XS[1] - M, -0.65, XS[1] + M, 4.2),
         "III": (XS[2] - M, 2.05, XS[2] + M, 8.0), "IV": (XS[3] - M, -0.65, XS[3] + M, 6.1)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p
for p in FRAME:   # no two frames overlap
    for q in FRAME:
        if p < q:
            a, b = FRAME[p], FRAME[q]
            assert a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1], (p, q)

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LANE = (FRAME["I"][2] + FRAME["II"][0]) / 2  # the arrow from 3 to 8 goes up between Parts I and II
GAP12 = (BOX[6][2] + BOX[7][0]) / 2  # the arrow from 6 to 12 goes down between Parts II and III
GAP23 = (BOX[7][2] + BOX[12][0]) / 2  # the arrow from 7 to 11 goes up between Parts III and IV
LOW = 1.75                           # the height of the arrow from 6 to 12 under the box of 7
ROUTE = {(3, 8): [(BOX[3][2] + g, YS[1]), (LANE, YS[1]), (LANE, YS[3]), (BOX[8][0] - g, YS[3])],
         (6, 9): [(AT[6][0], BOX[6][3] + g), (AT[6][0], YS[2]), (BOX[9][0] - g, YS[2])],
         (6, 12): [(BOX[6][2] + g, YS[1] - 0.25), (GAP12, YS[1] - 0.25), (GAP12, LOW), (XS[3] - 1.0, LOW),
                   (XS[3] - 1.0, BOX[12][1] - g)],
         (7, 11): [(BOX[7][2] + g, YS[1] + 0.25), (GAP23, YS[1] + 0.25), (GAP23, YS[2] - 0.25),
                   (BOX[11][0] - g, YS[2] - 0.25)],
         (8, 11): [(BOX[8][2] + g, YS[3]), (AT[11][0], YS[3]), (AT[11][0], BOX[11][3] + g)]}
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
assert set(ROUTE) == set(ARROWS)
# the three lanes run between the frames of two parts
assert FRAME["I"][2] < LANE < FRAME["II"][0] and FRAME["II"][2] < GAP12 < FRAME["III"][0]
assert FRAME["III"][2] < GAP23 < FRAME["IV"][0]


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

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in four labeled frames "
       "for the four parts. The boxes of Chapters 1, 2, 3, 5 and 12, which lead to the milestone, are shaded. Part I, "
       "on the left, is a column with Chapters 1, 2, 3 and 4 from top to bottom and an arrow from each to the next. "
       "Part II, at the bottom of the second column, has Chapter 6 above Chapter 5, with an arrow up from 5 to 6. "
       "Part III, at the top of the third column, has Chapters 8, 9 and 7 from top to bottom. Part IV, on the right, "
       "has Chapters 11, 12 and 10 from top to bottom. Arrows go right along the bottom row from 4 to 5 and from 5 to "
       "10. An arrow goes from 3 up and right to 8. From 6, arrows go right to 7, up and right to 9, and down and right "
       "under 7 to 12. Arrows go from 7 and from 8 to 11.")


@figure("p6-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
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
