"""A15, front matter, fig:a15-chapter-graph. The eleven chapters of A15 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter uses below, checks that they form no cycle, and draws only the arrows that do not follow from a chain
of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the reading
paths of the front matter section by section: each path contains every section that its sections use. NAMED has the
sections that name an earlier result only to compare with it, and a path can leave these out. Last it checks the
drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "1 Permutations", 2: "2 p-groups", 3: "3 Hall subgroups", 4: "4 Transfer", 5: "5 Fusion",
          6: "6 Frobenius", 7: "7 Fitting", 8: "8 Linear groups", 9: "9 Classical groups",
          10: "10 O'Nan-Scott", 11: "11 Simple groups"}
PARTS = {"I": [1, 2], "II": [3, 4, 5], "III": [6, 7], "IV": [8, 9], "V": [10, 11]}
COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4", "V": "series5"}
PART = {n: p for p, chs in PARTS.items() for n in chs}
MILESTONE = {10}  # the chapter that has the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/87_a15.md, Sections 3 and 4.
USES = {2: [1], 3: [1, 2], 4: [1], 5: [1, 2, 3, 4], 6: [1, 2, 3, 4, 5], 7: [1, 2, 3, 4], 8: [1, 4, 7], 9: [1, 8],
        10: [1, 3, 7], 11: [1, 2, 4, 6, 7, 8, 9, 10]}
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
assert ARROWS == [(1, 2), (1, 4), (2, 3), (3, 5), (3, 7), (4, 5), (4, 7), (5, 6), (6, 11), (7, 8), (7, 10), (8, 9),
                  (9, 11), (10, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. An empty list says that the section needs nothing
# before it, and a section that the list does not name uses only the section before it.
SECTIONS = {c: 9 for c in TITLES}
SEC_USES = {
    (1, 3): [(1, 1), (1, 2)], (1, 4): [(1, 1), (1, 3)], (1, 5): [(1, 1), (1, 3)], (1, 6): [(1, 1), (1, 2), (1, 3)],
    (1, 7): [(1, 1), (1, 3), (1, 6)], (1, 8): [(1, 1), (1, 2), (1, 3), (1, 7)], (1, 9): [(1, 1), (1, 8)],
    (2, 1): [(1, 1)], (2, 3): [(1, 6), (2, 1)], (2, 4): [(2, 1), (2, 2)], (2, 5): [(2, 1), (2, 2), (2, 3), (2, 4)],
    (2, 6): [(2, 1), (2, 2), (2, 3), (2, 5)], (2, 7): [(2, 1), (2, 2), (2, 3)], (2, 8): [(2, 1), (2, 5)],
    (2, 9): [(2, 1), (2, 2)],
    (3, 1): [(1, 1)], (3, 3): [(1, 6), (3, 1), (3, 2)], (3, 4): [(2, 2), (3, 1), (3, 3)],
    (3, 5): [(3, 1), (3, 2), (3, 3)], (3, 6): [(3, 1), (3, 5)], (3, 7): [(3, 1), (3, 5)],
    (3, 8): [(1, 6), (2, 1), (2, 3), (3, 1)], (3, 9): [(3, 1), (3, 2), (3, 5), (3, 8)],
    (4, 1): [(1, 2)], (4, 3): [(4, 2)], (4, 4): [(4, 1), (4, 2)], (4, 5): [(4, 4)], (4, 6): [(4, 2), (4, 4)],
    (4, 7): [(4, 4)], (4, 8): [(4, 2), (4, 3)], (4, 9): [(4, 2), (4, 3)],
    (5, 1): [(1, 1)], (5, 2): [(4, 4), (5, 1)], (5, 3): [(4, 2), (4, 4), (5, 1), (5, 2)], (5, 4): [(5, 1), (5, 2)],
    (5, 5): [(5, 1), (5, 4)], (5, 6): [(1, 6), (2, 1), (5, 2), (5, 3), (5, 4), (5, 5)],
    (5, 7): [(2, 4), (3, 1), (3, 2), (3, 4), (5, 4), (5, 6)], (5, 8): [(5, 1), (5, 2), (5, 4), (5, 5)],
    (5, 9): [(5, 1), (5, 3), (5, 5), (5, 6), (5, 7)],
    (6, 1): [], (6, 2): [(1, 1)], (6, 3): [(6, 2)], (6, 4): [(2, 5), (3, 4), (4, 5), (6, 2)], (6, 5): [(6, 2)],
    (6, 6): [(1, 6), (2, 4), (5, 7), (6, 2), (6, 4), (6, 5)], (6, 7): [(1, 7), (6, 2), (6, 4)],
    (6, 8): [(6, 3)], (6, 9): [(6, 2), (6, 4), (6, 5), (6, 6)],
    (7, 1): [], (7, 2): [(1, 6), (2, 3), (3, 8), (7, 1)], (7, 3): [(1, 6), (7, 2)],
    (7, 4): [(1, 6), (2, 2), (4, 8), (7, 1), (7, 3)], (7, 5): [(1, 6), (7, 1), (7, 2), (7, 4)],
    (7, 6): [(2, 2), (3, 2), (3, 4), (7, 2)], (7, 7): [(7, 1), (7, 4), (7, 5)],
    (7, 8): [(7, 2), (7, 4), (7, 5), (7, 7)], (7, 9): [(7, 2), (7, 4), (7, 5), (7, 8)],
    (8, 1): [(1, 7)], (8, 2): [(1, 7), (8, 1)], (8, 3): [(8, 1), (8, 2)],
    (8, 4): [(1, 1), (1, 3), (4, 7), (8, 1), (8, 2), (8, 3)], (8, 5): [(8, 2), (8, 4)],
    (8, 6): [(1, 7), (4, 4), (4, 7), (8, 1), (8, 2), (8, 3), (8, 4)], (8, 7): [(4, 7), (8, 1), (8, 2), (8, 4)],
    (8, 8): [(1, 7), (4, 8), (7, 7), (8, 2), (8, 6), (8, 7)], (8, 9): [(8, 2), (8, 7)],
    (9, 1): [], (9, 2): [(8, 2)], (9, 3): [(9, 2)], (9, 4): [(9, 1), (9, 2), (9, 3)],
    (9, 5): [(1, 3), (8, 2), (8, 3), (8, 4), (9, 2), (9, 3)],
    (9, 6): [(1, 3), (8, 3), (8, 4), (9, 2), (9, 3), (9, 4), (9, 5)],
    (9, 7): [(8, 2), (8, 3), (9, 1), (9, 2), (9, 4), (9, 6)], (9, 8): [(8, 5), (9, 3), (9, 4)],
    (9, 9): [(9, 2), (9, 3), (9, 4)],
    (10, 1): [(1, 6)], (10, 2): [(1, 1), (1, 3), (1, 6), (7, 7), (10, 1)], (10, 3): [(1, 6), (10, 1)],
    (10, 4): [(1, 3), (1, 6), (7, 7), (10, 1), (10, 2), (10, 3)],
    (10, 5): [(1, 2), (1, 6), (7, 7), (10, 1), (10, 2), (10, 3)],
    (10, 6): [(1, 3), (1, 4), (10, 1), (10, 2), (10, 4), (10, 5)],
    (10, 7): [(1, 2), (1, 6), (3, 4), (7, 7), (10, 1), (10, 2), (10, 3), (10, 4)],
    (10, 8): [(1, 2), (7, 7), (10, 1), (10, 2), (10, 3), (10, 4), (10, 5), (10, 6), (10, 7)],
    (10, 9): [(1, 2), (1, 3), (1, 4), (1, 6), (10, 1), (10, 2), (10, 4), (10, 5), (10, 7), (10, 8)],
    (11, 1): [(8, 6), (9, 8)], (11, 2): [(8, 6), (9, 8), (11, 1)],
    (11, 3): [(1, 2), (1, 3), (1, 7), (8, 2), (8, 4), (11, 1)], (11, 4): [],
    (11, 5): [(2, 5), (4, 4), (6, 8), (7, 5), (11, 2)], (11, 6): [(11, 2), (11, 3)],
    (11, 7): [(10, 8), (11, 2)], (11, 8): [(11, 2)], (11, 9): [(1, 9), (9, 8), (11, 1), (11, 2)],
}
# Results that a section names only to compare with them, or in a remark that nothing later uses. A reading path can
# leave these out. A chapter that adds such a remark adds it here.
NAMED = {(3, 4): [(2, 3)], (3, 9): [(2, 9)], (4, 3): [(3, 2)], (5, 2): [(2, 4), (2, 5)],
         (5, 3): [(4, 6)], (5, 5): [(3, 5)], (5, 8): [(4, 4)], (6, 4): [(4, 8)], (6, 5): [(3, 4), (6, 4)],
         (7, 6): [(7, 4), (7, 5)], (9, 8): [(8, 6), (9, 5), (9, 6)],
         (10, 8): [(4, 7)], (11, 1): [(1, 1), (4, 7)], (11, 2): [(7, 7), (9, 1), (9, 7)],
         (11, 3): [(1, 1), (6, 1), (11, 2)], (11, 4): [(6, 8)], (11, 5): [(5, 4), (5, 8)], (11, 7): [(1, 7), (7, 7)]}
for uses in (SEC_USES, NAMED):   # every section uses and names only sections before it
    assert all(u < x and x[1] <= SECTIONS[x[0]] and u[1] <= SECTIONS[u[0]] for x, us in uses.items() for u in us)


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


# The sections of a chapter use exactly the chapters that the chapter uses.
for c in SECTIONS:
    assert {u for s in range(1, SECTIONS[c] + 1) for u, _ in sec_uses(c, s)} - {c} == set(USES.get(c, [])), c


def sections(*parts):
    """The sections named by whole chapters, by (chapter, section) pairs and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        c, first, last = (p, 1, SECTIONS[p]) if isinstance(p, int) else (p[0], p[1], p[-1])
        out |= {(c, s) for s in range(first, last + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((1, 1, 4), (1, 6), (2, 1, 3), (3, 1, 4), (3, 8), (4, 1, 4), (4, 8), (7, 1, 5),
                          (7, 7), (10, 1, 8)),
    "local methods": sections((1, 1, 3), (1, 6, 7), (2, 1, 5), (3, 1, 4), (3, 8), (4, 1, 5), (4, 8),
                              (5, 1, 8), (6, 1, 6), (6, 8), (7, 1, 6)),
    "solvable groups": sections((1, 1, 3), (1, 6, 7), (2, 1, 5), 3, (4, 1, 2), (4, 4, 5), (6, 1, 2), (6, 5), (7, 1, 3),
                                (7, 6)),
    "linear and classical groups": sections((1, 1, 3), (1, 6, 7), (2, 1, 3), (3, 1), (3, 8), (4, 1, 4),
                                            (4, 7, 8), (7, 1, 5), (7, 7), 8, 9, (11, 1, 2)),
    "A24": sections(1, (2, 1, 3), (2, 7), (2, 9), (3, 1, 4), (3, 8), (4, 1, 4), (4, 7, 8), (7, 1, 5), (7, 7),
                    (8, 1, 7), (9, 1, 4), (9, 8), (10, 1, 9), (11, 1, 2), (11, 7, 8)),
    "A26": sections((1, 1, 3), (1, 6, 7), (2, 1, 2), (2, 4), (4, 1, 4), (4, 6, 8), (5, 1, 6), (5, 8), (6, 1, 3), (6, 8),
                    (8, 1, 7), (9, 1, 8), (11, 1, 2), (11, 8)),
    "one semester": sections((1, 1, 7), (2, 1, 5), (3, 1, 3), (3, 5), (3, 8), (4, 1, 4), (4, 7, 8), (5, 1, 4),
                             (7, 1, 5), (8, 1, 4)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box, in five columns and three rows.
W, H = 4.4, 1.3
XS = [2.2, 7.1, 12.5, 17.45, 22.4]
YS = [1.0, 3.5, 6.0]
AT = {1: (XS[0], YS[0]), 2: (XS[0], YS[2]), 3: (XS[1], YS[2]), 4: (XS[1], YS[0]), 5: (XS[4], YS[0]),
      6: (XS[4], YS[1]), 7: (XS[1], YS[1]), 8: (XS[2], YS[2]), 9: (XS[3], YS[2]), 10: (XS[2], YS[1]),
      11: (XS[3], YS[1])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away. The arrow from 7 to 8 climbs
# between the second and the third column at LANE. The arrow from 3 to 5 runs above the top row at TOP, down at the
# right edge at SIDE, and enters 5 from the right.
g = 0.1
LANE = (BOX[7][2] + BOX[10][0]) / 2
TOP, SIDE = BOX[3][3] + 0.5, BOX[5][2] + 0.45
ROUTE = {(7, 8): [(BOX[7][2] + g, YS[1] + 0.35), (LANE, YS[1] + 0.35), (LANE, YS[2]), (BOX[8][0] - g, YS[2])],
         (3, 5): [(XS[1], BOX[3][3] + g), (XS[1], TOP), (SIDE, TOP), (SIDE, YS[0]), (BOX[5][2] + g, YS[0])]}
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

ALT = ("Eleven boxes, one for each chapter of the book, with its number, a short title and its part. The boxes of each "
       "part share a color. They stand in three rows. The top row has 2, 3, 8 and 9 from left to right. The middle row "
       "has 7, 10, 11 and 6, and 7 stands below 3. The bottom row has 1 below 2, then 4 below 7, and 5 far to the right "
       "below 6. The box of Chapter 10, which has the milestone, has a thick frame. Arrows go from 1 up to 2 and right "
       "to 4, from 2 right to 3, from 3 down to 7 and from 4 up to 7. Two long arrows lead to 5: one from 4 along the "
       "bottom, and one from 3 over the top row and down the right side. An arrow goes from 5 up to 6. From 7 one arrow "
       "goes up to 8 and one goes right to 10. An arrow goes from 8 right to 9. Three arrows end at 11: from 9 above it, "
       "from 10 on its left and from 6 on its right.")


@figure("a15-front-chapter-graph", size=(FULL, 2.0), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[PART[n]]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=1.8 if n in MILESTONE else 0.6, fill=tint(col, 0.88))
        x, y = AT[n]
        c.text((x, y + 0.27), TITLES[n], size="footnotesize")
        c.text((x, y - 0.27), f"Part {PART[n]}", size="footnotesize", color="muted")
    for a, b in ARROWS:
        pts = ROUTE[a, b]
        if len(pts) == 2:
            c.arrow(*pts, width=0.6)
        else:
            c.polyline(pts, width=0.6, arrow="->")
