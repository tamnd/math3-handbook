"""P5, front matter, fig:p5-chapter-graph. The twelve chapters of P5 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Entropy", 2: "Information", 3: "Inequalities", 4: "Typical words", 5: "Source codes", 6: "Lempel-Ziv",
          7: "Capacity", 8: "Converse", 9: "Coding theorem", 10: "Normal noise", 11: "Distortion", 12: "Networks"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8, 9], "IV": [10, 11, 12]}
MILESTONE = {1, 2, 4, 7, 8, 9}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/78_p5.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2], 5: [1, 2, 4], 6: [1, 2, 4, 5], 7: [1, 2], 8: [1, 2, 7], 9: [1, 2, 4, 7, 8],
        10: [1, 2, 8, 9], 11: [1, 2, 4, 7, 8, 9, 10], 12: [1, 2, 7, 8, 9, 10]}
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
assert ARROWS == [(1, 2), (2, 3), (2, 4), (2, 7), (4, 5), (4, 9), (5, 6), (7, 8), (8, 9), (9, 10), (10, 11), (10, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use, from the table of
# docs/plan/78_p5.md, Section 4. Chapter 3 ends with two Link sections and Chapter 6 with one, and no section names one.
SECTIONS = {1: 8, 2: 9, 3: 11, 4: 8, 5: 8, 6: 8, 7: 8, 8: 7, 9: 8, 10: 8, 11: 9, 12: 9}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 3)], (1, 5): [(1, 3), (1, 4)], (1, 6): [(1, 3), (1, 4)],
    (1, 7): [(1, 3), (1, 5)], (1, 8): [(1, 3)],
    (2, 1): [], (2, 2): [(1, 3)], (2, 3): [(1, 4), (1, 5), (2, 2)], (2, 4): [(2, 2), (2, 3)],
    (2, 5): [(2, 2), (2, 3)], (2, 6): [(2, 3), (2, 5)], (2, 7): [(2, 2), (2, 5)], (2, 8): [(2, 2), (2, 5)],
    (2, 9): [(1, 3), (2, 2)],
    (3, 1): [], (3, 2): [(1, 4), (1, 5)], (3, 3): [(1, 5), (3, 2)],
    (3, 4): [(1, 3), (1, 4), (1, 5)], (3, 5): [(3, 4)], (3, 6): [(1, 3), (1, 4), (1, 5), (3, 4)],
    (3, 7): [(1, 3), (1, 4), (1, 5)], (3, 8): [(1, 4), (1, 5), (3, 2)], (3, 9): [(2, 3), (3, 2)],
    (3, 10): [], (3, 11): [],
    (4, 1): [], (4, 2): [(1, 3)], (4, 3): [(4, 2)], (4, 4): [(4, 3)], (4, 5): [(1, 3), (2, 2)],
    (4, 6): [(1, 4), (1, 5)], (4, 7): [(4, 2), (4, 6)], (4, 8): [(4, 6), (4, 7)],
    (5, 1): [], (5, 2): [(1, 2)], (5, 3): [(5, 2)], (5, 4): [(1, 3), (1, 4), (2, 2), (4, 2), (4, 6), (5, 3)],
    (5, 5): [(5, 3), (5, 4)], (5, 6): [(5, 3), (5, 4)], (5, 7): [(1, 2), (5, 3), (5, 6)], (5, 8): [(5, 7)],
    (6, 1): [], (6, 2): [(2, 2), (4, 6), (5, 4), (5, 7)], (6, 3): [(1, 3), (6, 2)],
    (6, 4): [(1, 3), (2, 2), (6, 2), (6, 3)], (6, 5): [(5, 2)],
    (6, 6): [(1, 3), (1, 4), (2, 2), (4, 2), (4, 6), (4, 7), (4, 8), (5, 4), (6, 5)],
    (6, 7): [(1, 4), (4, 6), (4, 8), (5, 3), (5, 4)], (6, 8): [],
    (7, 1): [], (7, 2): [(1, 2)], (7, 3): [(2, 3), (2, 4), (7, 2)], (7, 4): [(2, 2), (7, 3)],
    (7, 5): [(7, 3), (7, 4)], (7, 6): [(2, 5), (7, 3), (7, 4)], (7, 7): [(1, 5), (2, 3), (7, 3), (7, 4)],
    (7, 8): [(2, 2), (7, 3), (7, 4)],
    (8, 1): [], (8, 2): [(1, 3), (1, 4), (1, 5), (2, 5)], (8, 3): [(7, 2)],
    (8, 4): [(1, 7), (2, 5), (7, 3), (7, 7), (8, 2), (8, 3)], (8, 5): [(7, 3), (8, 2), (8, 3), (8, 4)],
    (8, 6): [(7, 4), (8, 3)], (8, 7): [(2, 3), (2, 4), (2, 5), (8, 2)],
    (9, 1): [], (9, 2): [(2, 3), (4, 2), (4, 3)], (9, 3): [(7, 3), (8, 3), (8, 4), (9, 2)],
    (9, 4): [(2, 3), (7, 3), (8, 3)], (9, 5): [(7, 3), (8, 3)], (9, 6): [(7, 5), (8, 3), (9, 4)],
    (9, 7): [(2, 3), (7, 5), (8, 3)], (9, 8): [(1, 4), (4, 3), (4, 6), (7, 7), (8, 2), (8, 4), (9, 3)],
    (10, 1): [], (10, 2): [(1, 3), (2, 2)], (10, 3): [(2, 2), (10, 2)], (10, 4): [(2, 3), (8, 3), (10, 2), (10, 3)],
    (10, 5): [(9, 4), (10, 4)], (10, 6): [(8, 6), (10, 3), (10, 4), (10, 5)],
    (10, 7): [(10, 3), (10, 4), (10, 5), (10, 6)], (10, 8): [(2, 3), (10, 2), (10, 3)],
    (11, 1): [], (11, 2): [(2, 3), (2, 4)], (11, 3): [(1, 5), (4, 5), (8, 2), (11, 2)],
    (11, 4): [(1, 4), (1, 5), (2, 3), (11, 2)],
    (11, 5): [(4, 2), (9, 2), (11, 2)], (11, 6): [(10, 2), (10, 8), (11, 2), (11, 5)],
    (11, 7): [(2, 2), (7, 4), (11, 2)],
    (11, 8): [(9, 6), (10, 2), (11, 6)], (11, 9): [(2, 5), (7, 7), (8, 3), (9, 3), (11, 4), (11, 5)],
    (12, 1): [], (12, 2): [(2, 3), (2, 4)], (12, 3): [(2, 3), (9, 2), (12, 2)],
    (12, 4): [(1, 3), (1, 4), (1, 5), (8, 2), (12, 2), (12, 3)],
    (12, 5): [(10, 3), (10, 4), (10, 5), (10, 6), (12, 2)], (12, 6): [(2, 5), (12, 2), (12, 4)],
    (12, 7): [(2, 3), (2, 5), (7, 5), (9, 2), (12, 3), (12, 6)], (12, 8): [(2, 5), (12, 4), (12, 6), (12, 7)],
    (12, 9): [(10, 5), (12, 4), (12, 5), (12, 6), (12, 7)],
}
# The sections that name another section only to compare with it. A reading path need not hold the section that it
# names.
NAMED = {(3, 2): [(2, 3)], (3, 9): [(3, 3), (3, 8)], (4, 2): [(2, 2)], (4, 3): [(2, 8)], (4, 5): [(4, 3)],
         (4, 7): [(4, 3)], (5, 7): [(6, 3)], (6, 2): [(4, 5)], (7, 8): [(6, 2)], (8, 4): [(9, 3)], (9, 3): [(8, 6)],
         (9, 5): [(9, 4)], (9, 7): [(9, 4)], (9, 8): [(4, 7), (4, 8)], (10, 6): [(8, 4)], (10, 8): [(10, 4)],
         (11, 4): [(7, 7)], (11, 5): [(9, 3), (11, 4)], (11, 6): [(11, 3), (11, 4)], (11, 7): [(7, 6), (11, 3)],
         (11, 9): [(9, 8)], (12, 7): [(12, 5)], (12, 8): [(10, 8)], (12, 9): [(8, 5)]}
LINKS = {(3, 10), (3, 11), (6, 8)}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert not any(SEC_USES[x] for x in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use the chapters that the chapter uses. Section 1.2 fixes the words and letters of the
# whole book. The list has it only where a section needs nothing else before it.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), c


def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((1, 2, 5), (1, 7, 7), (2, 2, 5), (4, 2, 3), (4, 6, 6), (7, 2, 4), (7, 7, 7), (8, 2, 4),
                          (9, 2, 3), (9, 8, 8)),
    "compression": sections((1, 2, 5), (2, 2, 2), (4, 2, 2), (4, 6, 8), (5, 2, 8), (6, 2, 3), (6, 5, 6)),
    "counting": sections((1, 2, 5), (3, 2, 8)),
    "statistics": sections((1, 2, 5), (2, 2, 5), (2, 7, 9), (7, 2, 4), (7, 8, 8), (8, 2, 2), (8, 7, 7)),
    "Gaussian channel": sections((1, 2, 5), (2, 2, 4), (7, 2, 4), (8, 3, 3), (8, 6, 6), (9, 4, 4), (10, 2, 7)),
    "storing with errors": sections((1, 2, 5), (1, 7, 7), (2, 2, 5), (4, 2, 3), (7, 2, 4), (7, 7, 7), (8, 2, 4),
                                    (9, 2, 3), (10, 2, 3), (10, 8, 8), (11, 2, 2), (11, 4, 6), (11, 9, 9)),
    "networks": sections((1, 2, 5), (2, 2, 5), (4, 2, 3), (7, 2, 5), (8, 2, 3), (8, 6, 6), (9, 2, 2), (9, 4, 4),
                         (10, 2, 6), (12, 2, 9)),
    "P19": sections((1, 2, 5), (1, 7, 7), (2, 2, 5), (4, 2, 3), (7, 2, 5), (7, 7, 7), (8, 2, 4), (8, 6, 6), (9, 2, 7),
                    (10, 2, 6)),
    "D8": sections((1, 2, 5), (2, 2, 3), (2, 5, 5), (3, 2, 2), (3, 4, 4), (3, 8, 9)),
    "one semester": sections((1, 2, 5), (1, 7, 7), (2, 2, 5), (2, 7, 7), (3, 4, 4), (4, 2, 3), (4, 6, 7), (5, 2, 7),
                             (6, 2, 3), (7, 2, 7), (8, 2, 4), (9, 2, 3), (9, 8, 8), (10, 2, 4)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
    assert not path & LINKS and all(s > 1 for _, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are five columns and three rows.
W, H = 4.0, 1.0
XS = [2.25, 7.2, 12.15, 17.1, 22.05]
YS = [0.8, 2.7, 4.6]
AT = {1: (XS[0], YS[2]), 2: (XS[0], YS[1]), 3: (XS[0], YS[0]), 4: (XS[1], YS[2]), 5: (XS[2], YS[2]), 6: (XS[3], YS[2]),
      7: (XS[1], YS[0]), 8: (XS[2], YS[0]), 9: (XS[3], YS[0]), 10: (XS[4], YS[1]), 11: (XS[4], YS[2]),
      12: (XS[4], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.15, 4.5, 6.1), "II": (4.95, 3.65, 19.35, 6.1), "III": (4.95, -0.15, 19.35, 2.3),
         "IV": (19.8, -0.15, 24.3, 6.1)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
GAP1, GAP2 = 4.725, 19.575   # the places of the arrows between Part I and Parts II and III, and before Part IV
MID = 2.975                  # the height of the arrow from 4 to 9, between Parts II and III
ROUTE = {(2, 4): [(BOX[2][2] + g, YS[1] + 0.25), (GAP1, YS[1] + 0.25), (GAP1, YS[2]), (BOX[4][0] - g, YS[2])],
         (2, 7): [(BOX[2][2] + g, YS[1] - 0.25), (GAP1, YS[1] - 0.25), (GAP1, YS[0]), (BOX[7][0] - g, YS[0])],
         (4, 9): [(AT[4][0], BOX[4][1] - g), (AT[4][0], MID), (AT[9][0], MID), (AT[9][0], BOX[9][3] + g)],
         (9, 10): [(BOX[9][2] + g, YS[0]), (GAP2, YS[0]), (GAP2, YS[1]), (BOX[10][0] - g, YS[1])]}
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
       "frames for the four parts. The boxes of Chapters 1, 2, 4, 7, 8 and 9, which have sections on the shortest path "
       "to the milestone, are shaded. Part I, on the left, is a column with Chapters 1, 2 and 3 from top to bottom. "
       "Part II, at the top in the middle, is a row with Chapters 4, 5 and 6 from left to right. Part III, below it, "
       "is a row with Chapters 7, 8 and 9. Part IV, on the right, is a column with Chapters 11, 10 and 12 from top to "
       "bottom. Arrows go down from 1 to 2 and from 2 to 3. An arrow from 2 runs up to 4, and one from 2 runs down to "
       "7. Arrows go right from 4 to 5, from 5 to 6, from 7 to 8 and from 8 to 9. An arrow from 4 runs between Parts "
       "II and III to 9, and an arrow from 9 runs up to 10. From 10 one arrow goes up to 11 and one goes down to 12.")


@figure("p5-front-chapter-graph", size=(FULL, 1.9), alt=ALT)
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
