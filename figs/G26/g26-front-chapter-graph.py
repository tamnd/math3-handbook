"""G26, front matter, fig:g26-chapter-graph. The twelve chapters of G26 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Helly", 2: "Convex bodies", 3: "Polytopes", 4: "Faces", 5: "Sums", 6: "Mixed volumes",
          7: "Log-concavity", 8: "Isoperimetry", 9: "Ellipsoids", 10: "Polar bodies", 11: "Facet areas",
          12: "Valuations"}
PARTS = {"I": [1, 2], "II": [3, 4], "III": [5, 6, 7, 8], "IV": [9, 10, 11, 12]}
MILESTONE = {1, 2, 3, 4, 5, 6, 7}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/90_g26.md, Section 4.
USES = {
    2: [1], 3: [1, 2], 4: [1, 3], 5: [1, 2], 6: [1, 2, 3, 5], 7: [2, 3, 4, 5, 6], 8: [2, 3, 5, 6], 9: [1, 6, 8],
    10: [1, 2, 3, 5, 6, 8, 9], 11: [2, 3, 5, 6, 8], 12: [1, 2, 3, 6, 11],
}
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
assert ARROWS == [
    (1, 2), (2, 3), (2, 5), (3, 4), (3, 6), (4, 7), (5, 6), (6, 7), (6, 8), (8, 9), (8, 11), (9, 10), (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use, from the table of
# docs/plan/90_g26.md, Section 4. An opening section uses none, and no later section uses it, with the exceptions that
# the assertions below name. The letters of Section 1.2 are free for every section, without an entry here.
SECTIONS = {1: 8, 2: 8, 3: 8, 4: 9, 5: 7, 6: 9, 7: 8, 8: 8, 9: 7, 10: 8, 11: 8, 12: 8}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 2)], (1, 5): [(1, 1), (1, 2), (1, 3), (1, 4)],
    (1, 6): [(1, 2)], (1, 7): [(1, 2), (1, 3), (1, 6)], (1, 8): [(1, 2), (1, 3), (1, 6)],
    (2, 1): [], (2, 2): [(1, 6)], (2, 3): [(1, 6), (2, 2)], (2, 4): [(2, 3)],
    (2, 5): [(1, 2), (1, 6), (2, 3), (2, 4)], (2, 6): [(1, 6), (2, 2), (2, 3), (2, 4), (2, 5)],
    (2, 7): [(1, 2), (1, 3), (1, 6), (1, 7), (2, 2), (2, 3)],
    (2, 8): [(1, 2), (1, 5), (1, 6), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7)],
    (3, 1): [], (3, 2): [], (3, 3): [(1, 2), (1, 6), (3, 2)], (3, 4): [(1, 2), (1, 6), (1, 7), (3, 3)],
    (3, 5): [(1, 6), (3, 3), (3, 4)], (3, 6): [(1, 6), (2, 3), (2, 7), (3, 4), (3, 5)],
    (3, 7): [(3, 4), (3, 5), (3, 6)], (3, 8): [(1, 7), (3, 3), (3, 4), (3, 6)],
    (4, 1): [], (4, 2): [(1, 2), (3, 4), (3, 5)], (4, 3): [(3, 4), (3, 5), (4, 2)],
    (4, 4): [(1, 2), (3, 4), (4, 2), (4, 3)], (4, 5): [(3, 4), (3, 5), (4, 2), (4, 3)],
    (4, 6): [(1, 2), (3, 4), (3, 5), (4, 2), (4, 3), (4, 4)], (4, 7): [(3, 4), (3, 5), (4, 5)],
    (4, 8): [(3, 4), (3, 5), (4, 2), (4, 5), (4, 6), (4, 7)], (4, 9): [(3, 3), (3, 4), (4, 2), (4, 4), (4, 5)],
    (5, 1): [], (5, 2): [], (5, 3): [(1, 2), (5, 2)], (5, 4): [(1, 2), (2, 3), (5, 2), (5, 3)],
    (5, 5): [(2, 3), (5, 2)], (5, 6): [(1, 2), (2, 3), (5, 2)], (5, 7): [],
    (6, 1): [], (6, 2): [(1, 2), (2, 3), (3, 4)], (6, 3): [(2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (6, 2)],
    (6, 4): [(1, 2), (2, 3), (2, 4), (2, 5), (2, 6), (3, 4), (5, 5), (6, 2), (6, 3)],
    (6, 5): [(3, 8), (6, 3), (6, 4)], (6, 6): [(2, 3), (2, 4), (2, 6), (6, 2), (6, 3), (6, 4)],
    (6, 7): [(1, 6), (2, 3), (2, 5), (2, 6), (3, 4), (5, 5), (6, 3), (6, 4), (6, 6)],
    (6, 8): [(2, 4), (6, 3), (6, 4), (6, 6), (6, 7)],
    (6, 9): [(1, 6), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (6, 3), (6, 4), (6, 5), (6, 6)],
    (7, 1): [], (7, 2): [], (7, 3): [(3, 4), (3, 5), (3, 6), (3, 7), (6, 2), (6, 3)],
    (7, 4): [(4, 4), (5, 2), (6, 2), (6, 3), (6, 4), (7, 2), (7, 3)],
    (7, 5): [(2, 6), (3, 7), (6, 3), (6, 4), (6, 7), (7, 2), (7, 4)], (7, 6): [(6, 5), (6, 9), (7, 2)],
    (7, 7): [(3, 3), (5, 3), (6, 3), (6, 4), (7, 5)], (7, 8): [(5, 4), (6, 2), (6, 4), (6, 6), (7, 5)],
    (8, 1): [], (8, 2): [(2, 4), (2, 6), (5, 5), (6, 2), (6, 4), (6, 6), (6, 7)],
    (8, 3): [(5, 2), (5, 4), (5, 5), (6, 4), (6, 7), (8, 2)],
    (8, 4): [(2, 3), (2, 4), (2, 5), (5, 3), (5, 5), (6, 7), (8, 2)],
    (8, 5): [(2, 3), (2, 5), (5, 2), (5, 4), (6, 7), (8, 4)],
    (8, 6): [(2, 3), (2, 4), (2, 6), (6, 7), (6, 8), (8, 2)],
    (8, 7): [(3, 4), (5, 4), (6, 2), (6, 4), (8, 2), (8, 3)], (8, 8): [],
    (9, 1): [], (9, 2): [], (9, 3): [(1, 2), (1, 3), (1, 6), (9, 2)], (9, 4): [(1, 6), (9, 2), (9, 3)], (9, 5): [],
    (9, 6): [(6, 4), (8, 2), (9, 3), (9, 5)], (9, 7): [(9, 2)],
    (10, 1): [],
    (10, 2): [(1, 2), (1, 6), (3, 5)],
    (10, 3): [(1, 6), (2, 3), (10, 2)],
    (10, 4): [(2, 2), (2, 3), (2, 4), (5, 2), (5, 3), (8, 4), (10, 2), (10, 3)],
    (10, 5): [(1, 2), (1, 3), (1, 6), (2, 2), (2, 3), (5, 2), (5, 3), (5, 4), (6, 3), (6, 4), (6, 6), (6, 8),
             (8, 4), (9, 2), (10, 2), (10, 3), (10, 4)],
    (10, 6): [(10, 2), (10, 3)],
    (10, 7): [(2, 4), (2, 5), (2, 6), (3, 5), (3, 8), (5, 3), (6, 5), (10, 1), (10, 2), (10, 3), (10, 6)],
    (10, 8): [],
    (11, 1): [], (11, 2): [(2, 4), (2, 6), (6, 2), (6, 4), (6, 6), (8, 2)],
    (11, 3): [(5, 4), (6, 4), (6, 6), (11, 2)],
    (11, 4): [(3, 3), (3, 4), (3, 6), (5, 4), (6, 2), (6, 4), (11, 2), (11, 3)],
    (11, 5): [(2, 5), (2, 6), (5, 5), (6, 4), (6, 6), (11, 2), (11, 3), (11, 4)],
    (11, 6): [(2, 3), (2, 4), (2, 6), (3, 8)], (11, 7): [(2, 3), (6, 6), (6, 8), (11, 2), (11, 3), (11, 6)],
    (11, 8): [(2, 6), (6, 9), (11, 2), (11, 3)],
    (12, 1): [(3, 3), (3, 4)], (12, 2): [(2, 3), (2, 4), (2, 5), (3, 4), (6, 7)], (12, 3): [(3, 4), (12, 1)],
    (12, 4): [(2, 4), (2, 6), (3, 3), (3, 4), (3, 8), (11, 6), (12, 2)], (12, 5): [(2, 6), (12, 2), (12, 4)],
    (12, 6): [(6, 7), (12, 2), (12, 5)],
    (12, 7): [(1, 2), (2, 5), (2, 8), (6, 4), (6, 6), (6, 7), (12, 2), (12, 6)], (12, 8): [],
}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
# Three opening sections are used by another section: 1.5 uses the intervals of 1.1, 10.7 the polygons of 10.1, and
# 12.3 the cuts of 12.1. Only the opening 12.1 has a proof that uses other sections.
assert {(c, s) for us in SEC_USES.values() for c, s in us if s == 1} == {(1, 1), (10, 1), (12, 1)}
assert {c for c in SECTIONS if SEC_USES[c, 1]} == {12}
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use the chapters that the chapter uses.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), c
def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections(
        (1, 2, 2), (1, 3, 3), (1, 6, 6), (1, 7, 7), (2, 2, 7), (3, 2, 7), (4, 2, 4), (5, 2, 5), (6, 2, 4),
        (6, 6, 6), (6, 7, 7), (7, 2, 5)),
    "Helly and Tverberg": sections(
        (1, 1, 6), (1, 8, 8)),
    "polytopes": sections(
        (1, 2, 2), (1, 3, 3), (1, 6, 6), (1, 7, 7), (3, 2, 5), (4, 2, 9)),
    "isoperimetric": sections(
        (1, 2, 2), (1, 3, 3), (1, 6, 6), (1, 7, 7), (2, 2, 7), (3, 2, 6), (5, 2, 5), (6, 2, 4), (6, 6, 6),
        (6, 7, 7), (8, 2, 5)),
    "John": sections(
        (1, 2, 2), (1, 3, 3), (1, 6, 6), (1, 7, 7), (2, 2, 7), (3, 2, 6), (5, 2, 5), (6, 2, 4), (6, 6, 6),
        (6, 7, 7), (8, 2, 2), (9, 2, 6)),
    "polar bodies": sections(
        (1, 2, 2), (1, 3, 3), (1, 6, 6), (1, 7, 7), (2, 2, 7), (3, 2, 6), (5, 2, 5), (6, 2, 4), (6, 6, 8),
        (8, 2, 2), (8, 4, 4), (9, 2, 2), (10, 2, 6)),
    "Minkowski problem": sections(
        (1, 2, 2), (1, 3, 3), (1, 6, 6), (1, 7, 7), (2, 2, 7), (3, 2, 6), (3, 8, 8), (5, 2, 5), (6, 2, 4),
        (6, 6, 8), (8, 2, 2), (11, 2, 7)),
    "third problem": sections(
        (1, 2, 2), (1, 3, 3), (1, 6, 6), (1, 7, 7), (3, 2, 4), (12, 1, 1), (12, 3, 3)),
    "Hadwiger": sections(
        (1, 1, 7), (2, 2, 8), (3, 2, 6), (3, 8, 8), (5, 2, 5), (6, 2, 4), (6, 6, 6), (6, 7, 7), (11, 6, 6),
        (12, 1, 7)),
    "one semester": sections(
        (1, 1, 7), (2, 2, 7), (3, 2, 7), (4, 2, 4), (5, 2, 5), (6, 2, 4), (6, 6, 6), (6, 7, 7), (7, 2, 5),
        (8, 2, 2), (8, 3, 3)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
    assert all(s > 1 or c in (1, 12) for c, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are four columns and four rows.
W, H = 4.1, 1.0
XS = [2.4, 7.3, 13.1, 18.0]
YS = [0.7, 3.4, 5.3, 8.0]
AT = {1: (XS[0], YS[3]), 2: (XS[1], YS[3]), 3: (XS[2], YS[3]), 4: (XS[3], YS[3]), 5: (XS[1], YS[2]),
      6: (XS[2], YS[2]), 7: (XS[3], YS[2]), 8: (XS[2], YS[1]), 9: (XS[1], YS[0]), 10: (XS[0], YS[0]),
      11: (XS[2], YS[0]), 12: (XS[3], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.1, 7.3, 9.6, 9.2), "II": (10.8, 7.3, 20.3, 9.2), "III": (5.0, 2.7, 20.3, 6.5),
         "IV": (0.1, 0.0, 20.3, 1.9)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
# The arrow from 8 to 9 runs to the left and then down.
ROUTE = {(8, 9): [(BOX[8][0] - g, YS[1]), (XS[1], YS[1]), (XS[1], BOX[9][3] + g)]}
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
       "frames for the four parts. The boxes of Chapters 1 to 7, which have sections on the shortest path to the "
       "milestone, are shaded. The top row has Part I with Chapters 1 and 2 from left to right, and then Part II with "
       "Chapters 3 and 4. Part III is below. Its upper row has Chapters 5, 6 and 7 below Chapters 2, 3 and 4, and its "
       "lower row has Chapter 8 below Chapter 6. The bottom row is Part IV with Chapters 10, 9, 11 and 12 from left to "
       "right. Arrows go right along the top row from 1 to 2, 2 to 3 and 3 to 4. Arrows go down from 2 to 5, from 3 to "
       "6 and from 4 to 7. Arrows go right from 5 to 6 and from 6 to 7. Arrows go down from 6 to 8 and from 8 to 11. An "
       "arrow from 8 goes left and then down to 9. An arrow goes left from 9 to 10, and one goes right from 11 to 12.")


@figure("g26-front-chapter-graph", size=(FULL, 2.3), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.06, y1 - 0.4), f"Part {p}", pos="right", color="accent")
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
