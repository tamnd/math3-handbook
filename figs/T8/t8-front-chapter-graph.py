"""T8, front matter, fig:t8-chapter-graph. The eleven chapters of T8 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Dirichlet's theorem", 2: "Continued fractions", 3: "$e$ and $\\pi$", 4: "Exponentials",
          5: "Gelfond-Schneider", 6: "Logarithms", 7: "Siegel's lemma", 8: "Roth's theorem", 9: "Subspace theorem",
          10: "Unit equations", 11: "Metric theory"}
PARTS = {"I": [1, 2], "II": [3, 4, 5, 6], "III": [7, 8, 9, 10], "IV": [11]}
MILESTONE = {5, 7, 8}   # the chapters that lead to the milestone
# The chapters that each chapter uses, from docs/plan/75_t8.md, Section 4.
USES = {3: [2], 4: [3], 6: [3, 5], 7: [1, 5], 8: [5, 7], 9: [1, 5, 7, 8], 10: [6, 7, 9], 11: [1, 2]}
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
assert ARROWS == [(1, 7), (1, 11), (2, 3), (2, 11), (3, 4), (3, 6), (5, 6), (5, 7), (6, 10), (7, 8), (8, 9), (9, 10)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use. The last sections of
# Chapters 1, 2 and 11 are the Link sections, and no section names them.
SECTIONS = {1: 9, 2: 9, 3: 8, 4: 8, 5: 8, 6: 8, 7: 8, 8: 9, 9: 9, 10: 9, 11: 9}
SEC_USES = {
    (1, 1): [], (1, 2): [(1, 1)], (1, 3): [(1, 2)], (1, 4): [], (1, 5): [(1, 4)],
    (1, 6): [(1, 2), (1, 3), (1, 4), (1, 5)], (1, 7): [(1, 6)], (1, 8): [(1, 4)], (1, 9): [(1, 2), (1, 3), (1, 4)],
    (2, 1): [], (2, 2): [(2, 1)], (2, 3): [(2, 2)], (2, 4): [(2, 2), (2, 3)], (2, 5): [], (2, 6): [], (2, 7): [],
    (2, 8): [(2, 2), (2, 3)], (2, 9): [(2, 2)],
    (3, 1): [(2, 6)], (3, 2): [(3, 1)], (3, 3): [(2, 6)], (3, 4): [(3, 1)], (3, 5): [(3, 4)],
    (3, 6): [(3, 4), (3, 5)], (3, 7): [(3, 3)], (3, 8): [(3, 2), (3, 3), (3, 5), (3, 7)],
    (4, 1): [], (4, 2): [(4, 1)], (4, 3): [(4, 2)], (4, 4): [(4, 3), (3, 4)], (4, 5): [(4, 1), (4, 3), (4, 4)],
    (4, 6): [(4, 1), (4, 5)], (4, 7): [(4, 1), (4, 5)], (4, 8): [(4, 1), (4, 5), (4, 6)],
    (5, 1): [], (5, 2): [], (5, 3): [(5, 2)], (5, 4): [(5, 2)], (5, 5): [(5, 1), (5, 2), (5, 3)],
    (5, 6): [(5, 1), (5, 2), (5, 5)], (5, 7): [(5, 1), (5, 6)], (5, 8): [(5, 1)],
    (6, 1): [], (6, 2): [(5, 2)], (6, 3): [(5, 2), (5, 3), (6, 1)], (6, 4): [(6, 2), (6, 3), (5, 2)],
    (6, 5): [(3, 6), (6, 1), (6, 3), (6, 4)], (6, 6): [(6, 1), (6, 2)], (6, 7): [(6, 2), (6, 6)],
    (6, 8): [(6, 1), (6, 6)],
    (7, 1): [], (7, 2): [(1, 4), (1, 5), (5, 3)], (7, 3): [], (7, 4): [(5, 3), (7, 1), (7, 3)], (7, 5): [(7, 4)],
    (7, 6): [(7, 1), (7, 3), (7, 4), (7, 5)], (7, 7): [(7, 1), (7, 6)], (7, 8): [(7, 3), (7, 6)],
    (8, 1): [(7, 1)], (8, 2): [(7, 3)], (8, 3): [], (8, 4): [(8, 2), (8, 3), (5, 3)], (8, 5): [(8, 2), (8, 4)],
    (8, 6): [(8, 2)], (8, 7): [(8, 1), (8, 4), (8, 5), (8, 6)], (8, 8): [(8, 5), (8, 7)], (8, 9): [(8, 1), (8, 7)],
    (9, 1): [(8, 1), (8, 7)], (9, 2): [(1, 2), (1, 6), (9, 1)], (9, 3): [(1, 4), (1, 5), (1, 6), (5, 2), (9, 1)],
    (9, 4): [(5, 3), (8, 2), (8, 3), (9, 3)], (9, 5): [(7, 2), (9, 3), (9, 4)], (9, 6): [(8, 6), (9, 4), (9, 5)],
    (9, 7): [(1, 4), (1, 5), (1, 6), (9, 1), (9, 3), (9, 4), (9, 5), (9, 6)], (9, 8): [(9, 1), (9, 3), (9, 7)],
    (9, 9): [(9, 1), (9, 7), (9, 8)],
    (10, 1): [(7, 6)], (10, 2): [(10, 1), (6, 2), (6, 6)], (10, 3): [(6, 2), (6, 6), (6, 7), (10, 2)], (10, 4): [],
    (10, 5): [(6, 2), (10, 4)], (10, 6): [(10, 2), (10, 5)], (10, 7): [(6, 2), (10, 5)], (10, 8): [],
    (10, 9): [(10, 5)],
    (11, 1): [], (11, 2): [(11, 1)], (11, 3): [(11, 1), (11, 2)], (11, 4): [(11, 1), (11, 2), (11, 3)],
    (11, 5): [(2, 6), (11, 1), (11, 2)], (11, 6): [(11, 5)], (11, 7): [(1, 2), (1, 3), (11, 1), (11, 2), (11, 3)],
    (11, 8): [(11, 6), (11, 7)], (11, 9): [(11, 3), (11, 6), (11, 7)],
}
# The sections that name another section only to compare with it, and those that take from it a statement that the
# section states again. A reader needs only the statement, so a reading path need not hold the section that it names.
NAMED = {
    (1, 4): [(1, 2)], (2, 6): [(2, 5)], (3, 1): [(2, 5)], (4, 1): [(3, 5), (3, 6)], (5, 1): [(3, 4), (4, 6)],
    (5, 5): [(4, 6)], (5, 8): [(4, 8), (5, 6)], (6, 1): [(4, 6), (5, 7)], (6, 8): [(6, 5), (10, 2)],
    (7, 1): [(3, 4), (5, 3)], (7, 2): [(6, 2)], (7, 8): [(7, 5)], (8, 1): [(2, 6), (7, 5), (7, 6)], (8, 3): [(7, 8)],
    (8, 6): [(7, 5)], (8, 7): [(7, 7)], (8, 8): [(2, 6), (5, 3)], (8, 9): [(2, 6)], (9, 8): [(8, 7), (8, 8)],
    (10, 1): [(7, 1), (7, 7)], (10, 6): [(6, 6)], (10, 7): [(9, 8)], (10, 8): [(6, 8)], (10, 9): [(9, 8), (10, 1)],
    (11, 9): [(1, 9)],
}
LINKS = {(1, 9), (2, 9), (11, 9)}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(s == SECTIONS[c] for c, s in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use the chapters that the chapter uses. Chapter 10 uses Chapter 9 only for the statement of
# the subspace theorem with several places.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])) - ({9} if c == 10 else set()), c


def sections(*parts):
    """The sections named by whole chapters and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        out |= chapter(p) if isinstance(p, int) else {(p[0], s) for s in range(p[1], p[2] + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((5, 2, 3), (7, 1, 1), (7, 3, 7), (8, 1, 7)),
    "transcendence": sections((2, 5, 6), 3, 4, 5, (6, 1, 5)),
    "equations": sections((5, 2, 3), (6, 1, 2), (6, 6, 7), (7, 1, 1), (7, 3, 7), 10),
    "almost all numbers": sections((1, 1, 3), (2, 1, 2), (2, 6, 6), (3, 1, 3), 11),
    "T21": sections((1, 1, 6), (5, 2, 3), (6, 1, 2), (6, 6, 7), 7, 8, 9, 10),
    "T22": sections((2, 5, 6), 3, 4, 5, 6),
    "X8": sections(1, (2, 1, 3), (2, 6, 6), (3, 1, 3), 11),
    "one semester": sections((1, 1, 7), (2, 1, 2), (2, 5, 6), (3, 1, 6), (5, 1, 7), (7, 1, 7), (8, 1, 8), (11, 1, 5)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Parts II and III are columns of four
# boxes. Part I is a column with a box at the top and one at the bottom, and Part IV is a small frame between them and
# Part II.
W, H = 5.2, 1.0
XS = [2.75, 8.9, 15.05, 21.2]
YS = [0.8, 2.7, 4.6, 6.5]
AT = {1: (XS[0], YS[3]), 2: (XS[0], YS[0]), 11: (XS[1], (YS[1] + YS[2]) / 2),
      5: (XS[2], YS[3]), 6: (XS[2], YS[2]), 4: (XS[2], YS[1]), 3: (XS[2], YS[0]),
      7: (XS[3], YS[3]), 8: (XS[3], YS[2]), 9: (XS[3], YS[1]), 10: (XS[3], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.65, 5.5, 8.0), "II": (12.3, -0.65, 17.8, 8.0), "III": (18.45, -0.65, 23.95, 8.0),
         "IV": (6.15, 2.75, 11.65, 5.15)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
TOP = 8.4                    # the height of the arrow from 1 to 7, above the frames
LEFT, GAP = 11.975, 18.125   # the places of the arrow from 3 to 6, left of Part II, and from 6 to 10, right of it
ROUTE = {(1, 7): [(AT[1][0], BOX[1][3] + g), (AT[1][0], TOP), (AT[7][0], TOP), (AT[7][0], BOX[7][3] + g)],
         (3, 6): [(BOX[3][0] - g, YS[0] + 0.25), (LEFT, YS[0] + 0.25), (LEFT, YS[2]), (BOX[6][0] - g, YS[2])],
         (1, 11): [(BOX[1][2] + g, YS[3]), (AT[11][0], YS[3]), (AT[11][0], BOX[11][3] + g)],
         (2, 3): [(BOX[2][2] + g, YS[0] - 0.25), (BOX[3][0] - g, YS[0] - 0.25)],
         (2, 11): [(BOX[2][2] + g, YS[0] + 0.25), (AT[11][0], YS[0] + 0.25), (AT[11][0], BOX[11][1] - g)],
         (6, 10): [(BOX[6][2] + g, YS[2]), (GAP, YS[2]), (GAP, YS[0]), (BOX[10][0] - g, YS[0])]}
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

ALT = ("Eleven small boxes, one for each chapter of the book, with its number and a short title, in four labeled frames "
       "for the four parts. The boxes of Chapters 5, 7 and 8, which lead to the milestone, are shaded. Part I, on the "
       "left, has Chapter 1 at the top and Chapter 2 at the bottom. Part IV, a small frame beside it, has Chapter 11. "
       "Part II is a column with Chapters 5, 6, 4 and 3 from top to bottom. Part III, on the right, is a column with "
       "Chapters 7, 8, 9 and 10 from top to bottom and an arrow from each to the next. Arrows go down from 5 to 6 and up "
       "from 3 to 4, and one goes round 4 from 3 up to 6. Arrows go right from 2 to 3 and from 5 to 7, and one goes from "
       "6 down to 10. An arrow runs above all frames from 1 to 7. Arrows go from 1 down to 11 and from 2 up to 11.")


@figure("t8-front-chapter-graph", size=(FULL, 2.6), alt=ALT)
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
