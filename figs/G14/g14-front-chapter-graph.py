"""G14, front matter, fig:g14-chapter-graph. The thirteen chapters of G14 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Sheaves", 2: "Covers", 3: "Twists", 4: "Finiteness", 5: "Duality", 6: "Curves", 7: "Surfaces",
          8: "Families", 9: "Polynomials", 10: "De Rham", 11: "Frobenius", 12: "Cycles", 13: "Chern classes"}
PARTS = {"I": [1, 2, 3], "II": [4, 5], "III": [6, 7, 8, 9], "IV": [10, 11, 12, 13]}
MILESTONE = {1, 2, 3, 4, 5, 6, 7}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/89_g14.md, Section 4.
USES = {
    2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [1, 2, 3, 4, 5], 7: [1, 2, 3, 4, 5, 6], 8: [1, 2, 3, 4],
    9: [1, 2, 3, 4, 6, 7, 8], 10: [1, 2, 3, 4, 5], 11: [2, 4, 5, 8, 10], 12: [4, 8, 9], 13: [3, 5, 6, 7, 8, 12],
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
    (1, 2), (2, 3), (3, 4), (4, 5), (4, 8), (5, 6), (5, 10), (6, 7), (7, 9), (8, 9), (8, 11), (9, 12), (10, 11),
    (12, 13)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use, from the table of
# docs/plan/89_g14.md, Section 4. An opening section uses none, and no later section uses it. The letters of Section 1.2
# are free for every section, without an entry here.
SECTIONS = {1: 7, 2: 8, 3: 7, 4: 7, 5: 9, 6: 8, 7: 9, 8: 8, 9: 7, 10: 6, 11: 4, 12: 5, 13: 5}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 2)],
    (1, 5): [(1, 2), (1, 3), (1, 4)], (1, 6): [(1, 2), (1, 3), (1, 4)],
    (1, 7): [(1, 2)],
    (2, 1): [], (2, 2): [(1, 2), (1, 4)], (2, 3): [(2, 2)], (2, 4): [(1, 3), (1, 4), (2, 2), (2, 3)],
    (2, 5): [(1, 3), (2, 3), (2, 4)], (2, 6): [(1, 7), (2, 3), (2, 4)],
    (2, 7): [(1, 4), (2, 3), (2, 4), (2, 5), (2, 6)],
    (2, 8): [(1, 2), (1, 3), (1, 4), (2, 2), (2, 3), (2, 4), (2, 7)],
    (3, 1): [], (3, 2): [(2, 2), (2, 4), (2, 7)], (3, 3): [(3, 2)], (3, 4): [(1, 3), (1, 5), (3, 2)],
    (3, 5): [(1, 3), (3, 2), (3, 3)],
    (3, 6): [(1, 3), (1, 6), (3, 2), (3, 5)], (3, 7): [(1, 7), (2, 6), (3, 2), (3, 3), (3, 4)],
    (4, 1): [], (4, 2): [(1, 7), (2, 3), (2, 4), (2, 6), (3, 2)], (4, 3): [(3, 4), (4, 2)],
    (4, 4): [(1, 3), (2, 5), (2, 6), (4, 2)], (4, 5): [(1, 7), (2, 4), (2, 6), (4, 2)],
    (4, 6): [(1, 5), (2, 6), (2, 7), (2, 8), (3, 2), (3, 4), (4, 2), (4, 5)],
    (4, 7): [(3, 2), (3, 5), (4, 2)],
    (5, 1): [], (5, 2): [(1, 2), (1, 6), (2, 3), (4, 2)], (5, 3): [(2, 4), (3, 2), (3, 3), (4, 2), (5, 2)],
    (5, 4): [(1, 3), (1, 5), (4, 2), (5, 2), (5, 3)], (5, 5): [],
    (5, 6): [(2, 8), (4, 2), (4, 5), (5, 2), (5, 3), (5, 4), (5, 5)],
    (5, 7): [(2, 6), (3, 4), (5, 2), (5, 4), (5, 5), (5, 6)],
    (5, 8): [(4, 5), (5, 2), (5, 4), (5, 7)], (5, 9): [],
    (6, 1): [], (6, 2): [(2, 6), (3, 2), (4, 4), (4, 5), (4, 6)],
    (6, 3): [(4, 6), (5, 4), (5, 5), (5, 6), (5, 7), (6, 2)], (6, 4): [(2, 7), (4, 2), (4, 5), (6, 2), (6, 3)],
    (6, 5): [(1, 6), (1, 7), (4, 6), (5, 7), (5, 8), (6, 3), (6, 4)], (6, 6): [(6, 2), (6, 3), (6, 4)],
    (6, 7): [(3, 4), (4, 2), (5, 7), (6, 2), (6, 3), (6, 4)], (6, 8): [(1, 6), (6, 2), (6, 3)],
    (7, 1): [], (7, 2): [(2, 8), (4, 6), (5, 5), (6, 2)],
    (7, 3): [(3, 2), (3, 4), (4, 5), (4, 6), (5, 7), (7, 2)], (7, 4): [(7, 2)],
    (7, 5): [(1, 7), (2, 6), (2, 7), (3, 2), (7, 2), (7, 3), (7, 4)],
    (7, 6): [(6, 2), (6, 4), (7, 2), (7, 3), (7, 5)], (7, 7): [(4, 2), (4, 4), (6, 2), (6, 4), (7, 2), (7, 3)],
    (7, 8): [(2, 8), (4, 6), (7, 2), (7, 3), (7, 6)],
    (7, 9): [(1, 7), (3, 3), (3, 7), (5, 7), (7, 2), (7, 3), (7, 5), (7, 6)],
    (8, 1): [], (8, 2): [(1, 6), (2, 2), (2, 4), (2, 7), (3, 2), (3, 4), (4, 5)],
    (8, 3): [(2, 6), (2, 7), (3, 4), (4, 2), (4, 3), (4, 6), (8, 2)],
    (8, 4): [(2, 6), (2, 7), (3, 4), (4, 5), (8, 2), (8, 3)],
    (8, 5): [(2, 6), (2, 7), (3, 2), (3, 7), (8, 2), (8, 3), (8, 4)],
    (8, 6): [(1, 5), (1, 6), (2, 3), (2, 4), (2, 5), (3, 2), (3, 4)],
    (8, 7): [(1, 4), (1, 7), (2, 6), (2, 7), (4, 5), (8, 2)],
    (8, 8): [(1, 5), (2, 6), (2, 7), (3, 4), (3, 7), (4, 5), (8, 3), (8, 7)],
    (9, 1): [], (9, 2): [(2, 6), (3, 2), (4, 2), (4, 3), (4, 6), (4, 7), (6, 2)],
    (9, 3): [(1, 7), (2, 6), (3, 7), (4, 5), (4, 6), (6, 2), (7, 2), (9, 2)],
    (9, 4): [(2, 7), (4, 2), (8, 3), (9, 2)], (9, 5): [(8, 3), (9, 2), (9, 4)],
    (9, 6): [(1, 7), (2, 6), (4, 5), (4, 6), (4, 7), (9, 2)], (9, 7): [(2, 7), (4, 2), (4, 7), (9, 2), (9, 4)],
    (10, 1): [], (10, 2): [(1, 2), (2, 2), (2, 3), (2, 8)], (10, 3): [(3, 4), (3, 5), (10, 2)],
    (10, 4): [(2, 4), (2, 7), (3, 2), (3, 4), (4, 5), (5, 7), (5, 8), (10, 2), (10, 3)],
    (10, 5): [(1, 6), (2, 8), (3, 3), (4, 2), (5, 6), (5, 7), (5, 8), (10, 2), (10, 3), (10, 4)],
    (10, 6): [(10, 2), (10, 3), (10, 4)],
    (11, 1): [], (11, 2): [(2, 6), (2, 7), (10, 2)], (11, 3): [(2, 2), (2, 5), (10, 2), (10, 4), (11, 2)],
    (11, 4): [(2, 6), (2, 7), (4, 4), (4, 5), (5, 7), (8, 2), (10, 2), (10, 4), (11, 2), (11, 3)],
    (12, 1): [], (12, 2): [], (12, 3): [(8, 8), (12, 2)],
    (12, 4): [(4, 5), (9, 2), (12, 2), (12, 3)],
    (12, 5): [(4, 5), (9, 3), (12, 2), (12, 3), (12, 4)],
    (13, 1): [], (13, 2): [(12, 3), (12, 4), (12, 5)], (13, 3): [(8, 6), (12, 2), (12, 3), (12, 4), (12, 5), (13, 2)],
    (13, 4): [(5, 5), (12, 3), (12, 4), (12, 5), (13, 2), (13, 3)],
    (13, 5): [(3, 2), (6, 3), (7, 3), (7, 9), (13, 2), (13, 4)],
}
# The sections that name another section only to compare with it. A reading path need not hold the section that it
# names.
NAMED = {
    (3, 3): [(2, 8)], (3, 4): [(2, 4)], (4, 4): [(2, 8)], (4, 5): [(4, 4)], (4, 7): [(4, 6)],
    (5, 1): [(3, 2), (4, 2)], (5, 5): [(5, 4)], (5, 7): [(3, 5)], (5, 9): [(5, 4), (5, 6), (5, 7)], (6, 2): [(3, 6)],
    (6, 3): [(5, 8)], (6, 8): [(3, 6)], (7, 5): [(6, 5)], (7, 7): [(7, 9)], (7, 8): [(6, 3), (6, 6)],
    (7, 9): [(13, 5)], (8, 3): [(3, 6)],
    (8, 4): [(5, 7)], (8, 6): [(5, 7), (6, 3)], (9, 3): [(7, 7), (7, 9)],
    (10, 4): [(10, 5)], (11, 2): [(7, 8)], (11, 4): [(3, 5)],
    (12, 2): [(12, 3)], (12, 4): [(6, 4), (6, 5)], (12, 5): [(7, 2)],
    (13, 1): [(12, 5)], (13, 2): [(5, 5), (7, 9), (8, 6), (13, 3)], (13, 4): [(5, 1), (7, 2)],
}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(s == 1 for us in SEC_USES.values() for _, s in us)   # no section uses an opening section
assert not any(SEC_USES[c, 1] for c in SECTIONS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use the chapters that the chapter uses.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), c
assert {x for c in (6, 7) for x in chapter(c) if any(x in SEC_USES[y] for y in chapter(9))} == {(6, 2), (7, 2)}


def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 4), (4, 2, 2), (4, 4, 6), (5, 2, 7), (6, 2, 2), (6, 3, 3), (7, 2, 2), (7, 3, 3)),
    "affine schemes": sections(
        (1, 2, 4), (1, 7, 7), (2, 2, 7)),
    "curves": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 4), (4, 2, 2), (4, 4, 6), (5, 2, 8), (6, 2, 7)),
    "surfaces": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 4), (4, 2, 2), (4, 4, 6), (5, 2, 7), (6, 2, 4), (7, 2, 8)),
    "families": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 4), (3, 7, 7), (4, 2, 3), (4, 5, 6), (8, 2, 8)),
    "deformations": sections(
        (1, 2, 7), (2, 2, 7), (3, 2, 2), (3, 4, 4), (8, 6, 6)),
    "Hilbert polynomials": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 5), (3, 7, 7), (4, 2, 7), (5, 5, 5), (6, 2, 2), (7, 2, 2), (8, 2, 2),
        (8, 3, 3), (9, 2, 7)),
    "de Rham": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 5), (4, 2, 6), (5, 2, 8), (8, 2, 2), (10, 2, 6), (11, 2, 4)),
    "Chow groups": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 5), (3, 7, 7), (4, 2, 7), (5, 5, 5), (6, 2, 2),
        (7, 2, 2), (8, 2, 3), (8, 6, 8), (9, 2, 3), (12, 2, 5), (13, 2, 4)),
    "one semester": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 4), (4, 2, 6), (5, 2, 7), (6, 2, 4), (6, 6, 6), (7, 2, 2), (7, 3, 3)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
    assert all(s > 1 for _, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are five columns and three rows.
W, H = 4.0, 1.0
XS = [2.25, 6.9, 11.55, 17.1, 21.75]
YS = [0.7, 2.55, 5.65]
AT = {1: (XS[0], YS[2]), 2: (XS[1], YS[2]), 3: (XS[2], YS[2]), 4: (XS[3], YS[2]), 5: (XS[4], YS[2]),
      6: (XS[4], YS[1]), 7: (XS[4], YS[0]), 8: (XS[3], YS[1]), 9: (XS[3], YS[0]), 10: (XS[1], YS[1]),
      11: (XS[2], YS[1]), 12: (XS[2], YS[0]), 13: (XS[1], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 4.95, 13.8, 6.85), "II": (14.85, 4.95, 24.0, 6.85), "III": (14.85, -0.05, 24.0, 3.75),
         "IV": (4.65, -0.05, 13.8, 3.75)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
TOP, LEFT = 7.25, -0.4   # the arrow from 5 to 10 runs above and to the left of Part I
ROUTE = {(5, 10): [(AT[5][0], BOX[5][3] + g), (AT[5][0], TOP), (LEFT, TOP), (LEFT, YS[1]), (BOX[10][0] - g, YS[1])],
         (4, 8): [(AT[4][0] + 0.8, BOX[4][1] - g), (AT[8][0] + 0.8, BOX[8][3] + g)]}   # clear of the name of Part III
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

ALT = ("Thirteen small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts. The boxes of Chapters 1 to 7, which have sections on the shortest path to the "
       "milestone, are shaded. The top row has Part I with Chapters 1, 2 and 3 from left to right, and then Part II "
       "with Chapters 4 and 5. Part III is below Part II with Chapters 8 and 6 in its upper row and Chapters 9 and 7 "
       "in its lower row. Part IV is on the left of Part III. It has Chapters 10 and 11 in its upper row and Chapters "
       "13 and 12 in its lower row. Arrows go right along the top row from 1 to 2, 2 to 3, 3 to 4 and 4 to 5. Arrows go "
       "down from 4 to 8, from 8 to 9, from 5 to 6 and from 6 to 7. Arrows go left from 7 to 9, from 9 to 12, from 12 "
       "to 13 and from 8 to 11. An arrow goes right from 10 to 11. A long arrow from 5 runs above Part I and down on "
       "its left side, and then right to 10.")


@figure("g14-front-chapter-graph", size=(FULL, 2.1), alt=ALT)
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
