"""G11, front matter, fig:g11-chapter-graph. The eleven chapters of G11 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Bundles as maps", 2: "Stiefel-Whitney", 3: "Thom and Euler", 4: "Chern", 5: "Pontryagin",
          6: "Curvature", 7: "Cobordism", 8: "K-theory", 9: "Periodicity", 10: "Signatures", 11: "Index theorem"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8, 9], "IV": [10, 11]}
MILESTONE = {1, 2, 3, 4, 5, 7, 10}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/110_g11.md, Section 4.
USES = {
    2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [1, 2, 3, 4, 5], 7: [1, 2, 3, 5], 8: [1, 3, 4],
    9: [1, 2, 3, 4, 5, 8], 10: [1, 2, 3, 4, 5, 7], 11: [3, 4, 5, 8, 9, 10],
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
    (1, 2), (2, 3), (3, 4), (4, 5), (4, 8), (5, 6), (5, 7), (5, 9), (7, 10), (8, 9), (9, 11), (10, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the statements and proofs of a section use, from the table of
# docs/plan/110_g11.md, Section 4. A section without an entry uses none. The notation of Section 1.4 is free for every
# section, without an entry here.
SECTIONS = {1: 9, 2: 9, 3: 9, 4: 9, 5: 8, 6: 9, 7: 8, 8: 8, 9: 9, 10: 8, 11: 7}
SEC_USES = {
    (1, 3): [(1, 2)], (1, 4): [(1, 2)], (1, 5): [(1, 2), (1, 3), (1, 4)], (1, 6): [(1, 2), (1, 3)],
    (1, 7): [(1, 2), (1, 3), (1, 6)], (1, 8): [(1, 4), (1, 5), (1, 7)], (1, 9): [(1, 2), (1, 3), (1, 5)],
    (2, 2): [(1, 2), (1, 3)], (2, 3): [(1, 2), (1, 5), (2, 2)], (2, 4): [(1, 2), (2, 2), (2, 3)],
    (2, 5): [(1, 9), (2, 3), (2, 4)], (2, 6): [(1, 4), (1, 5), (2, 3), (2, 4)],
    (2, 7): [(1, 3), (1, 5), (1, 6), (1, 7), (2, 3), (2, 4)], (2, 8): [(1, 9), (2, 3), (2, 5)],
    (3, 2): [(1, 2)], (3, 3): [(1, 2), (1, 3), (2, 2), (3, 2)], (3, 4): [(3, 2), (3, 3)], (3, 5): [(3, 3), (3, 4)],
    (3, 6): [(1, 9), (3, 2), (3, 3), (3, 4)], (3, 7): [(2, 3), (2, 4), (3, 3), (3, 4), (3, 6)],
    (3, 8): [(1, 6), (1, 7), (3, 4), (3, 6)],
    (4, 2): [(1, 2), (1, 5), (2, 2), (2, 3), (2, 4)],
    (4, 3): [(1, 5), (1, 7), (2, 3), (2, 4), (3, 4), (3, 7), (4, 2)],
    (4, 4): [(1, 4), (1, 5), (2, 2), (2, 4), (2, 6), (4, 2)], (4, 5): [(2, 5), (3, 6), (4, 2), (4, 3)],
    (4, 6): [(2, 4), (4, 2)], (4, 7): [(3, 6), (4, 3), (4, 4), (4, 5), (4, 6)],
    (4, 8): [(3, 6), (4, 2), (4, 3), (4, 5)],
    (5, 2): [(3, 4), (4, 2), (4, 3), (4, 6)], (5, 3): [(2, 5), (4, 5), (5, 2)],
    (5, 4): [(1, 6), (1, 7), (3, 4), (3, 6), (4, 3), (4, 8), (5, 2), (5, 3)],
    (5, 5): [(1, 4), (1, 5), (1, 8), (3, 5), (5, 2)], (5, 6): [(1, 9), (2, 4), (2, 8), (4, 6), (5, 2), (5, 3)],
    (5, 7): [(2, 5), (3, 4), (3, 6), (5, 2), (5, 3)],
    (6, 2): [(2, 4)], (6, 3): [(6, 2)], (6, 4): [(1, 5), (1, 9), (2, 4), (4, 2), (4, 4), (4, 5), (5, 2), (6, 3)],
    (6, 5): [(1, 5), (1, 9), (3, 4), (5, 2), (5, 5), (6, 2), (6, 3), (6, 4)], (6, 6): [(3, 6), (6, 3), (6, 5)],
    (6, 7): [(6, 3), (6, 4), (6, 5)], (6, 8): [(4, 5), (5, 4), (6, 4), (6, 6)],
    (7, 2): [(1, 5), (1, 9), (3, 2), (3, 3)], (7, 3): [(5, 6)], (7, 4): [(1, 3), (1, 7)],
    (7, 5): [(1, 7), (3, 3), (3, 5), (3, 6), (7, 4)],
    (7, 6): [(1, 7), (1, 9), (2, 2), (3, 3), (5, 5), (5, 6), (7, 2), (7, 3), (7, 4), (7, 5)],
    (8, 2): [(1, 2), (1, 3)], (8, 3): [(1, 2), (1, 3), (8, 2)], (8, 4): [(8, 2), (8, 3)],
    (8, 5): [(1, 5), (1, 6), (1, 7), (8, 2)], (8, 6): [(4, 2), (4, 3), (4, 6), (8, 2), (8, 4)],
    (8, 7): [(1, 2), (1, 3), (3, 3), (3, 4), (4, 2), (4, 6), (8, 2), (8, 3), (8, 6)],
    (8, 8): [(1, 6), (1, 7), (8, 2), (8, 5)],
    (9, 2): [(1, 2), (1, 3), (1, 6)], (9, 3): [(1, 2), (1, 3), (9, 2)], (9, 4): [(8, 2), (8, 4), (9, 2), (9, 3)],
    (9, 5): [(1, 7), (8, 3), (8, 4), (8, 5), (9, 4)],
    (9, 6): [(1, 2), (2, 2), (2, 4), (8, 2), (8, 3), (8, 4), (9, 5)],
    (9, 7): [(2, 5), (4, 6), (8, 3), (8, 4), (8, 6), (9, 5), (9, 6)],
    (9, 8): [(3, 4), (3, 6), (4, 3), (4, 8), (5, 4), (8, 3), (8, 6), (8, 7), (9, 5), (9, 6)],
    (10, 2): [(2, 4), (4, 6), (5, 2), (5, 6), (7, 6)], (10, 3): [(5, 3), (10, 2)],
    (10, 4): [(7, 6), (10, 2), (10, 3)], (10, 5): [(5, 3), (5, 4), (5, 6), (10, 3), (10, 4)],
    (10, 6): [(1, 6), (1, 7), (3, 5), (5, 2), (5, 4), (7, 5), (10, 4)],
    (10, 7): [(4, 5), (4, 6), (5, 2), (10, 2), (10, 3), (10, 4)],
    (11, 3): [(11, 2)], (11, 4): [(8, 7), (9, 5), (9, 8), (11, 2)],
    (11, 5): [(3, 3), (3, 4), (5, 2), (8, 6), (8, 7), (9, 8), (11, 4)],
    (11, 6): [(3, 6), (4, 6), (5, 2), (8, 6), (10, 3), (10, 7), (11, 5)],
}
assert all(1 <= s <= SECTIONS[c] for x, us in SEC_USES.items() for c, s in [x, *us])
assert not any((c, 1) in SEC_USES for c in SECTIONS)            # an opening section uses no other section
assert all(s > 1 for us in SEC_USES.values() for _, s in us)    # and no other section uses an opening section
assert all(u < x for x, us in SEC_USES.items() for u in us)     # every section uses only sections before it

# The sections of a chapter use the chapters that the chapter uses.
for c in SECTIONS:
    used = {u for (b, _), us in SEC_USES.items() if b == c for u, _ in us} - {c}
    assert used == set(USES.get(c, [])), c


def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections(
        (1, 2, 9), (2, 2, 5), (2, 8, 8), (3, 2, 7), (4, 2, 2), (4, 3, 3), (4, 5, 5), (4, 6, 6), (5, 2, 2), (5, 3, 3),
        (5, 5, 5), (5, 6, 6), (7, 2, 6), (10, 2, 4)),
    "projective spaces": sections(
        (1, 2, 5), (1, 9, 9), (2, 2, 5), (2, 8, 8)),
    "27 lines": sections(
        (1, 2, 7), (1, 9, 9), (2, 2, 6), (3, 2, 4), (3, 6, 6), (3, 7, 7), (4, 2, 7)),
    "Gauss-Bonnet-Chern": sections(
        (1, 2, 9), (2, 2, 6), (3, 2, 7), (4, 2, 6), (5, 2, 2), (5, 5, 5), (6, 2, 6)),
    "oriented cobordism": sections(
        (1, 2, 9), (2, 2, 5), (2, 8, 8), (3, 2, 7), (4, 2, 2), (4, 3, 3), (4, 5, 5), (4, 6, 6), (5, 2, 2), (5, 3, 3),
        (5, 5, 5), (5, 6, 6), (7, 2, 6)),
    "parallelizable spheres": sections(
        (1, 2, 7), (1, 9, 9), (2, 2, 5), (3, 2, 4), (3, 6, 6), (3, 7, 7), (4, 2, 2), (4, 3, 3), (4, 6, 6), (8, 2, 6),
        (9, 2, 7)),
    "homotopy types": sections(
        (1, 2, 9), (2, 2, 5), (2, 8, 8), (3, 2, 7), (4, 2, 2), (4, 3, 3), (4, 5, 5), (4, 6, 6), (4, 8, 8), (5, 2, 6),
        (7, 2, 6), (10, 2, 4), (10, 6, 6)),
    "index theorem": sections(
        (1, 2, 9), (2, 2, 5), (2, 8, 8), (3, 2, 7), (4, 2, 2), (4, 3, 3), (4, 5, 5), (4, 6, 6), (4, 8, 8), (5, 2, 6),
        (7, 2, 6), (8, 2, 7), (9, 2, 6), (9, 8, 8), (10, 2, 4), (10, 7, 7), (11, 2, 2), (11, 4, 6)),
    "one semester": sections(
        (1, 2, 9), (2, 2, 6), (2, 8, 8), (3, 2, 8), (4, 2, 7), (5, 2, 2), (5, 3, 3), (5, 5, 5), (5, 7, 7),
        (6, 2, 6)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES.get(x, []) for x in path)) - path
    assert not missing, (name, missing)
    assert all(1 < s <= SECTIONS[c] for c, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are three columns and four rows,
# one row for each part, with the name of the part at the left.
W, H = 4.7, 1.0
XS = [5.1, 11.2, 17.3]
YS = [0.85, 3.05, 5.25, 7.45]
AT = {1: (XS[0], YS[3]), 2: (XS[1], YS[3]), 3: (XS[2], YS[3]), 4: (XS[2], YS[2]), 5: (XS[1], YS[2]),
      6: (XS[0], YS[2]), 7: (XS[0], YS[1]), 8: (XS[2], YS[1]), 9: (XS[1], YS[1]), 10: (XS[0], YS[0]),
      11: (XS[1], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
FRAME = {p: (0.1, y - 0.8, 20.3, y + 0.8) for p, y in zip(PARTS, reversed(YS))}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
# The arrow from 5 to 7 leaves to the left of the arrow from 5 to 9, and it runs between the frames of Parts II and III.
OUT, BETWEEN = XS[1] - 1.5, (YS[1] + YS[2]) / 2
ROUTE = {(5, 7): [(OUT, BOX[5][1] - g), (OUT, BETWEEN), (XS[0], BETWEEN), (XS[0], BOX[7][3] + g)]}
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

ALT = ("Eleven small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts, one below the other. The boxes of Chapters 1 to 5, 7 and 10, which have sections on "
       "the shortest path to the milestone, are shaded. Part I at the top has Chapters 1, 2 and 3 from left to right. "
       "Part II has Chapters 6, 5 and 4 from left to right. Part III has Chapters 7, 9 and 8 from left to right. "
       "Part IV at the bottom has Chapter 10 at the left and Chapter 11 in the middle. Arrows go right from 1 to 2 and "
       "from 2 to 3. An arrow goes down from 3 to 4. Arrows go left from 4 to 5 and from 5 to 6. Arrows go down from 4 "
       "to 8 and from 5 to 9. An arrow from 5 goes down, then left and then down to 7. An arrow goes left from 8 to 9. "
       "Arrows go down from 7 to 10 and from 9 to 11. An arrow goes right from 10 to 11.")


@figure("g11-front-chapter-graph", size=(FULL, 2.1), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.1, (y0 + y1) / 2), f"Part {p}", pos="right", color="accent")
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
