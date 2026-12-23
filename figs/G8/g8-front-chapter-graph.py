"""G8, front matter, fig:g8-chapter-graph. The twelve chapters of G8 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses of the
chapters from the uses of their sections below, and it draws only the arrows that do not follow from a chain of others
(the transitive reduction). It checks that the drawn arrows give back every use. It also checks the reading paths of
the front matter section by section: each path contains every section that its sections use. Last it checks the
drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Metrics", 2: "Connections", 3: "Geodesics", 4: "Curvature", 5: "Jacobi fields", 6: "Hopf-Rinow",
          7: "Bonnet-Myers", 8: "Hadamard", 9: "Comparison", 10: "Space forms", 11: "Symmetric", 12: "Bochner"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8, 9], "IV": [10, 11, 12]}
MILESTONE = {1, 2, 3, 4, 5, 6, 7}   # the chapters that hold the proof of the milestone
# The chapters that each chapter uses, from docs/plan/62_g8.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [1, 2, 3], 7: [1, 2, 3, 4, 5, 6],
        8: [1, 2, 3, 4, 5, 6, 7], 9: [2, 3, 4, 5, 6, 7], 10: [1, 3, 4, 5, 6, 7, 8], 11: [1, 2, 3, 4, 5, 6, 7, 8],
        12: [1, 2, 3, 4, 5, 6, 7, 10]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 6), (4, 5), (5, 7), (6, 7), (7, 8), (7, 9), (8, 10), (8, 11), (10, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows
assert all((7, c) in FULL_REACH for c in range(8, 13))   # as the caption says

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it. The sections of LINKS are the Link sections, and no section names them.
SECTIONS = {1: 9, 2: 10, 3: 10, 4: 9, 5: 9, 6: 9, 7: 9, 8: 10, 9: 10, 10: 10, 11: 10, 12: 8}
SEC_USES = {
    (1, 4): [(1, 2)], (1, 5): [(1, 2)], (1, 6): [(1, 3)], (1, 7): [(1, 2), (1, 4), (1, 6)],
    (1, 8): [(1, 3), (1, 4)], (1, 9): [(1, 2), (1, 6)],
    (2, 1): [(1, 1)], (2, 2): [(2, 1), (1, 2)], (2, 5): [(2, 3), (2, 4)], (2, 7): [(2, 4)],
    (2, 8): [(2, 7), (2, 4), (1, 2), (1, 7), (1, 8)], (2, 9): [(2, 7), (2, 3)], (2, 10): [(2, 6)],
    (3, 1): [(2, 3), (2, 7)], (3, 2): [(3, 1), (1, 6), (2, 7)], (3, 5): [(3, 4), (2, 7)], (3, 6): [(3, 3), (3, 4)],
    (3, 7): [(3, 2), (2, 8), (1, 7)], (3, 8): [(3, 4), (1, 4)], (3, 9): [(3, 3), (2, 9)], (3, 10): [(3, 7)],
    (4, 1): [(3, 3)], (4, 2): [(4, 1), (2, 5), (2, 7)], (4, 3): [(4, 2), (1, 6)], (4, 4): [(4, 3), (3, 3)],
    (4, 5): [(4, 4), (3, 3), (3, 4), (1, 8)], (4, 6): [(4, 3), (2, 7), (3, 3)],
    (4, 7): [(4, 3), (2, 8), (1, 3), (2, 9)], (4, 8): [(4, 3), (2, 8), (1, 4), (1, 7)], (4, 9): [(4, 7), (2, 8)],
    (5, 1): [(3, 4), (4, 3)], (5, 2): [(5, 1), (3, 5), (4, 2)], (5, 3): [(5, 2), (3, 3), (4, 3), (1, 3)],
    (5, 5): [(5, 3), (5, 4), (4, 3)], (5, 6): [(5, 3), (4, 4), (1, 8)], (5, 7): [(5, 3), (4, 3), (3, 4)],
    (5, 8): [(5, 4), (2, 8), (3, 7), (4, 6), (4, 8)], (5, 9): [(5, 4), (3, 9)],
    (6, 1): [(3, 4)], (6, 2): [(6, 1), (3, 2)], (6, 3): [(6, 2), (3, 4)], (6, 4): [(6, 3), (1, 7), (3, 7)],
    (6, 5): [(6, 3)], (6, 6): [(6, 3), (1, 5), (3, 3)], (6, 7): [(6, 3), (6, 6), (3, 4)],
    (6, 8): [(6, 3), (3, 3), (3, 4)], (6, 9): [(6, 7), (2, 9)],
    (7, 1): [(3, 5)], (7, 2): [(7, 1), (3, 5), (4, 3), (4, 6)], (7, 3): [(7, 2), (5, 2), (5, 4)],
    (7, 5): [(7, 3), (6, 3), (1, 8)], (7, 6): [(7, 2), (6, 3), (6, 6), (4, 4), (1, 5)],
    (7, 7): [(7, 6), (4, 8), (1, 7)], (7, 8): [(7, 2), (6, 7), (4, 3), (4, 6), (2, 3)],
    (7, 9): [(7, 4), (7, 5), (3, 9), (5, 9)],
    (8, 1): [(5, 5), (4, 3)], (8, 2): [(8, 1), (5, 5), (6, 6)], (8, 3): [(8, 2), (7, 2), (2, 8), (3, 5)],
    (8, 5): [(8, 2), (8, 3), (8, 4)], (8, 6): [(8, 4), (6, 7)], (8, 7): [(8, 6), (8, 4)], (8, 8): [(8, 4), (1, 6)],
    (8, 9): [(8, 5), (1, 6)], (8, 10): [(8, 4), (8, 7)],
    (9, 1): [(5, 1), (4, 3)], (9, 2): [(9, 1), (5, 6), (5, 3), (2, 8)], (9, 3): [(9, 2), (7, 3), (5, 4)],
    (9, 4): [(9, 3), (6, 3)], (9, 5): [(9, 4), (9, 2), (7, 5)], (9, 6): [(7, 5), (7, 8), (9, 3), (6, 7)],
    (9, 7): [(9, 5), (9, 6)], (9, 8): [(9, 5), (6, 6)], (9, 9): [(9, 5), (3, 9)], (9, 10): [(9, 7), (9, 8)],
    (10, 1): [(1, 5), (5, 7)], (10, 2): [(10, 1), (1, 5), (3, 3), (4, 3), (5, 3), (5, 4), (5, 7), (6, 6), (8, 5)],
    (10, 3): [(10, 2), (1, 3), (1, 7), (3, 2), (3, 3), (6, 3), (6, 4), (8, 9)], (10, 4): [(10, 2), (10, 3), (7, 8)],
    (10, 5): [(10, 4), (1, 7)], (10, 6): [(10, 2), (10, 3), (8, 2)], (10, 7): [(10, 6), (1, 5), (8, 2)],
    (10, 8): [(10, 2), (10, 3), (10, 4), (10, 5), (6, 3)], (10, 9): [(10, 8), (1, 5), (8, 6)], (10, 10): [(10, 8)],
    (11, 1): [(1, 7), (3, 3)], (11, 2): [(11, 1), (1, 7), (2, 3), (2, 7), (2, 8), (3, 3), (6, 3), (6, 4)],
    (11, 3): [(11, 2), (3, 3), (4, 2), (4, 3), (5, 3), (5, 7), (6, 6)], (11, 4): [(11, 2), (1, 4), (1, 7), (6, 8)],
    (11, 5): [(11, 2), (11, 4), (4, 6), (4, 8), (5, 3), (5, 8)],
    (11, 6): [(11, 3), (11, 4), (11, 5), (3, 3), (7, 6), (8, 2)],
    (11, 7): [(11, 1), (11, 2), (11, 5), (8, 2), (8, 3)], (11, 8): [(11, 4), (11, 5), (11, 6), (11, 7), (4, 6)],
    (11, 9): [(11, 7), (11, 8), (3, 5), (8, 3), (8, 5), (8, 9)], (11, 10): [(11, 6), (11, 8)],
    (12, 1): [(2, 8), (2, 4), (1, 8)], (12, 2): [(12, 1), (1, 5), (1, 7), (2, 8)],
    (12, 3): [(12, 2), (4, 4), (4, 2), (2, 5), (2, 8), (3, 3)],
    (12, 4): [(12, 2), (12, 3), (7, 6), (10, 2), (10, 6), (10, 7)],
    (12, 5): [(12, 3), (2, 8), (5, 8), (6, 8), (10, 8)],
    (12, 6): [(12, 1), (12, 3), (1, 3), (1, 4), (2, 7), (3, 4), (4, 8), (5, 3), (6, 3), (6, 8)],
    (12, 7): [(12, 1), (12, 2), (12, 3), (4, 3), (4, 4), (4, 8)], (12, 8): [(12, 2), (12, 6), (4, 3), (6, 9)],
}
LINKS = {(2, 10), (3, 10), (8, 10), (9, 10), (10, 10), (11, 10)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(s == SECTIONS[c] for c, s in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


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
    "milestone": sections((1, 1, 3), (1, 5, 6), (2, 1, 5), (2, 7, 7), (3, 1, 5), (4, 1, 4), (4, 6, 6), (5, 1, 4),
                          (6, 1, 3), (6, 6, 6), (7, 1, 2), (7, 6, 6)),
    "G11": sections(1, 2, (3, 1, 5), (4, 1, 4), (4, 6, 9)),
    "G20 and G41": sections(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12),
    "N21": sections(1, 2, 3, 4, 5, 6, 7),
    "N34 and G44": sections(1, 2, 3, 4, 5, 6, 7, (12, 1, 3), (12, 6, 8)),
    "G30 and G31": sections(1, 2, 3, 4, 5, 6, 7, 8, 10, 11),
    "C15": sections(1, 2, 3, 4, 5, (6, 1, 3), (7, 1, 3)),
    "one semester": sections((1, 1, 8), (2, 1, 5), (2, 7, 8), (3, 1, 7), (4, 1, 6), (4, 8, 8), (5, 1, 7), (6, 1, 4),
                             (6, 6, 7), (7, 1, 3), (7, 6, 8), (8, 1, 3)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Parts I and II are the two upper rows,
# and Parts IV and III the two lower rows. The path of the arrows starts at Chapter 1 at the top left, goes to the
# right to Chapter 7, and comes back to the left below. The arrow from 8 to 10 leaves the bottom of 8 and
# runs to the left between the lower rows.
W, H = 5.0, 1.0
XS = [2.75, 8.9, 15.0, 20.8]
YS = [0.8, 3.6, 6.8, 8.6]
AT = {1: (XS[0], YS[3]), 2: (XS[0], YS[2]), 3: (XS[1], YS[2]), 4: (XS[2], YS[3]), 5: (XS[3], YS[3]),
      6: (XS[2], YS[2]), 7: (XS[3], YS[1]), 8: (XS[2], YS[1]), 9: (XS[3], YS[0]), 10: (XS[0], YS[0]),
      11: (XS[1], YS[1]), 12: (XS[1], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 5.9, 11.65, 10.0), "II": (12.3, 5.9, 23.5, 10.0), "III": (12.3, -0.1, 23.5, 5.0),
         "IV": (0.0, -0.1, 11.65, 5.0)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LOW = 2.2   # the height at which the arrow from 8 to 10 runs to the left
X7, Y7 = AT[7]
ROUTE = {(3, 4): [(AT[3][0], BOX[3][3] + g), (AT[3][0], AT[4][1]), (BOX[4][0] - g, AT[4][1])],
         (6, 7): [(BOX[6][2] + g, AT[6][1]), (X7 - 1.2, AT[6][1]), (X7 - 1.2, BOX[7][3] + g)],
         (8, 10): [(AT[8][0], BOX[8][1] - g), (AT[8][0], LOW), (AT[10][0], LOW), (AT[10][0], BOX[10][3] + g)]}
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
       "frames for the four parts. The boxes of Chapters 1 to 7, which hold the proof of the milestone, are shaded. "
       "Part I is at the top left. It has Chapter 1 above Chapter 2 and Chapter 3 to the right of 2, with arrows down "
       "from 1 to 2 and right from 2 to 3. Part II is at the top right. It has Chapter 4, with Chapter 5 to its right "
       "and Chapter 6 below it. An arrow goes up and right from 3 to 4, one goes right from 3 to 6, and one goes right "
       "from 4 to 5. Part III is at the bottom right. It has Chapter 7, with Chapter 8 to its left and Chapter 9 below "
       "it. Arrows go down from 5 to 7, and right and down from 6 to 7. Part IV is at the bottom left, with Chapter 11 "
       "above Chapter 12 and Chapter 10 at the lower left. Two arrows leave Chapter 7: left to 8 and down to 9. "
       "Two arrows leave Chapter 8: left to 11, and down and left to 10. An arrow goes right from 10 to 12.")


@figure("g8-front-chapter-graph", size=(FULL, 2.75), alt=ALT)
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
