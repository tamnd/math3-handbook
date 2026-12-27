"""F8, front matter, fig:f8-chapter-graph. The thirteen chapters of F8 in their five parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. NAMED has
the sections that point to an earlier result only in an example, a remark, a question or a part that nothing later
needs, and a path can leave these out. Last it checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Models and maps", 2: "Compactness", 3: "Ultraproducts", 4: "Elimination", 5: "Closed fields",
          6: "Real fields", 7: "Types", 8: "Countable models", 9: "Random graph", 10: "Morley rank",
          11: "Categoricity", 12: "Stability", 13: "O-minimality"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8, 9], "IV": [10, 11], "V": [12, 13]}
MILESTONE = {11}  # the chapter that has the milestone
# The chapters that each chapter uses, from the references in the sections of the finished chapters.
USES = {2: [1], 3: [1], 4: [1, 2], 5: [1, 3, 4], 6: [1, 4], 7: [1, 4, 5, 6], 8: [1, 4, 7], 9: [1, 3, 4, 7, 8],
        10: [1, 5, 7], 11: [1, 2, 5, 7, 8, 10], 12: [1, 2, 4, 5, 7, 9, 10], 13: [1, 4, 6]}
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
assert ARROWS == [(1, 2), (1, 3), (2, 4), (3, 5), (4, 5), (4, 6), (5, 7), (6, 7), (6, 13), (7, 8), (7, 10), (8, 9),
                  (8, 11), (9, 12), (10, 11), (10, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. An empty list says that the section needs nothing
# before it, and a section that the list does not name uses the section before it.
SECTIONS = {c: 9 for c in TITLES}
SEC_USES = {
    (1, 5): [(1, 1)], (1, 6): [(1, 2)], (1, 8): [(1, 4), (1, 6)], (1, 9): [(1, 2), (1, 8)],
    (2, 1): [(1, 2)], (2, 2): [(1, 3), (2, 1)], (2, 4): [(1, 3), (1, 7), (2, 2)], (2, 5): [(1, 5), (2, 4)],
    (2, 6): [(1, 4), (1, 5), (2, 2)], (2, 8): [(2, 1)], (2, 9): [(2, 2), (2, 8)],
    (3, 1): [(1, 1)], (3, 2): [(1, 2), (3, 1)], (3, 3): [(1, 7), (3, 2)], (3, 4): [(3, 2)], (3, 5): [(1, 6), (3, 3)],
    (3, 6): [(1, 4), (3, 4), (3, 5)], (3, 7): [(3, 5)], (3, 8): [(3, 2)], (3, 9): [(3, 4)],
    (4, 1): [(1, 1)], (4, 2): [(1, 7), (4, 1)], (4, 3): [(1, 3), (4, 2)], (4, 4): [(1, 5), (2, 4), (4, 3)],
    (4, 5): [(4, 3)], (4, 6): [(4, 3)], (4, 7): [(1, 3), (2, 5), (4, 4)], (4, 8): [(2, 4), (2, 5), (4, 7)],
    (4, 9): [(4, 6)],
    (5, 1): [(4, 1)], (5, 2): [(4, 3), (5, 1)], (5, 4): [(5, 2)], (5, 5): [(1, 8), (5, 3)], (5, 6): [(5, 5)],
    (5, 7): [(1, 9), (5, 5)], (5, 8): [(3, 3), (5, 2), (5, 4)], (5, 9): [(5, 6), (5, 8)],
    (6, 1): [(4, 1)], (6, 5): [(6, 3), (6, 4)], (6, 6): [(4, 3), (6, 5)], (6, 7): [(1, 8), (6, 6)],
    (6, 8): [(6, 2), (6, 6)], (6, 9): [(6, 6)],
    (7, 1): [(4, 2)], (7, 2): [(1, 3), (1, 4), (1, 5), (4, 5), (5, 2), (7, 1)], (7, 4): [(4, 2), (7, 3)],
    (7, 5): [(1, 5), (7, 2)], (7, 7): [(1, 8), (7, 4), (7, 6)], (7, 8): [(4, 5), (5, 2), (6, 7), (7, 6)],
    (7, 9): [(7, 4), (7, 5)],
    (8, 1): [(1, 1)], (8, 2): [(7, 3), (8, 1)], (8, 5): [(7, 6), (8, 4)], (8, 6): [(4, 5), (8, 5)],
    (8, 7): [(4, 5), (8, 5), (8, 6)], (8, 9): [(1, 5), (8, 3)],
    (9, 1): [(1, 1)], (9, 2): [(1, 3), (9, 1)], (9, 3): [(1, 5), (9, 2)],
    (9, 5): [(4, 3), (7, 9), (8, 6), (9, 3), (9, 4)], (9, 7): [(1, 7), (3, 7), (9, 6)], (9, 8): [(8, 6), (9, 6)],
    (9, 9): [(9, 7), (9, 8)],
    (10, 1): [(1, 1)], (10, 2): [(5, 3), (7, 5), (7, 6), (10, 1)], (10, 3): [(7, 3), (10, 2)],
    (10, 5): [(1, 8), (5, 3), (7, 2), (10, 1)], (10, 6): [(1, 7), (5, 5), (10, 5)], (10, 7): [(5, 5), (10, 3), (10, 6)],
    (10, 8): [(10, 3), (10, 4)], (10, 9): [(1, 9), (10, 4), (10, 8)],
    (11, 1): [(1, 7), (5, 3), (10, 4)], (11, 2): [(1, 2), (2, 9), (7, 2), (11, 1)], (11, 3): [(10, 4), (11, 2)],
    (11, 4): [(5, 5), (7, 6), (8, 2), (8, 4), (10, 4)], (11, 5): [(1, 5), (7, 6), (8, 4), (11, 1)],
    (11, 6): [(10, 4), (11, 3), (11, 4), (11, 5)], (11, 7): [(8, 4), (10, 5), (11, 4), (11, 6)],
    (11, 8): [(10, 6), (11, 3), (11, 4), (11, 7)],
    (12, 1): [(1, 1), (5, 3)], (12, 2): [(2, 8), (2, 9), (4, 5), (9, 6), (12, 1)], (12, 3): [(7, 3), (12, 2)],
    (12, 4): [(10, 4), (10, 7), (12, 3)], (12, 5): [(7, 7), (12, 4)], (12, 6): [(2, 9), (12, 5)],
    (12, 7): [(1, 9), (10, 7), (12, 6)], (12, 8): [(2, 9), (9, 6), (12, 3), (12, 7)], (12, 9): [(12, 3)],
    (13, 1): [(4, 1), (6, 7)], (13, 2): [(4, 5), (6, 3), (6, 7), (13, 1)], (13, 3): [(1, 9), (13, 2)],
    (13, 4): [(13, 2), (13, 3)], (13, 8): [(13, 6)], (13, 9): [(6, 9), (13, 7)],
}
# Results that a section names only in an example, a remark, a question or a part that nothing later needs. A reading
# path can leave these out.
NAMED = {(4, 6): [(4, 4)], (5, 2): [(2, 5), (4, 4), (4, 8)], (6, 6): [(4, 4)], (7, 4): [(6, 6)], (7, 5): [(3, 4)],
         (7, 6): [(3, 4), (3, 6)], (8, 4): [(6, 5), (6, 6)], (8, 5): [(7, 7), (7, 8)], (9, 3): [(4, 3)],
         (10, 4): [(8, 5)], (11, 7): [(10, 8)], (12, 3): [(10, 8)]}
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
MAIN = sections((1, 1, 8), (2, 1, 2), (2, 8, 9), (4, 1, 3), (4, 5), (5, 1, 3), (5, 5), (7, 1, 3), (7, 5, 6), (8, 1, 4),
                (10, 1, 6), (11, 1, 8))
PATHS = {
    "milestone": MAIN,
    "fields": sections((1, 1, 4), (1, 6, 9), (3, 1, 3), (3, 5), (3, 7), (4, 1, 3), 5, 6),
    "graphs": sections((1, 1, 7), (2, 1, 2), (2, 8, 9), (3, 1, 3), (3, 5), (3, 7), (4, 1, 3), (4, 5), (5, 1, 3),
                       (7, 1, 6), (7, 9), (8, 1, 6), 9, (12, 1, 3), (12, 9)),
    "F18": sections((1, 1, 4), (1, 6, 9), (4, 1, 3), (4, 5), (5, 1, 4), (6, 1, 7), (6, 9), 13),
    "F19": sections(1, (2, 1, 2), (2, 8, 9), (4, 1, 3), (4, 5), (5, 1, 3), (5, 5), (7, 1, 7), (7, 9), (8, 1, 8),
                    (9, 1, 6), (10, 1, 7), (11, 1, 8), 12),
    "one semester": MAIN | sections((3, 1, 3), (3, 5), (3, 7), (4, 6), (5, 4), (5, 6), (5, 8, 9)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Parts I, II and III are the first three
# columns, Part IV is the upper part of the last column, and Part V is the bottom row on the right.
W, H = 5.0, 1.0
XS = [2.75, 8.75, 14.75, 20.75]
YS = [1.0, 3.5, 5.7, 7.9]
AT = {1: (XS[0], YS[2]), 2: (XS[0], YS[1]), 3: (XS[0], YS[3]), 4: (XS[1], YS[1]), 5: (XS[1], YS[2]), 6: (XS[1], YS[0]),
      7: (XS[2], YS[1]), 8: (XS[2], YS[2]), 9: (XS[2], YS[3]), 10: (XS[3], YS[1]), 11: (XS[3], YS[2]),
      12: (XS[3], YS[0]), 13: (XS[2], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 2.75, 5.5, 9.3), "II": (6.0, 0.2, 11.5, 7.1), "III": (12.0, 2.75, 17.5, 9.3),
         "IV": (18.0, 2.75, 23.5, 7.1), "V": (12.0, 0.2, 23.5, 2.4)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LANE = 11.75   # the arrows from 5 and 6 to 7 run between the frames of Parts II and III
LANE1 = 5.75   # the arrow from 3 to 5 runs down between the frames of Parts I and II
D = 0.22       # 5 and 6 reach the box of 7 at two heights, and the arrow from 6 to 7 starts above the one to 13
LANE2 = 23.9   # the arrow from 9 to 12 runs along the top and down on the right of all frames
ROUTE = {(3, 5): [(BOX[3][2] + g, YS[3]), (LANE1, YS[3]), (LANE1, YS[2]), (BOX[5][0] - g, YS[2])],
         (5, 7): [(BOX[5][2] + g, YS[2]), (LANE, YS[2]), (LANE, YS[1] + D), (BOX[7][0] - g, YS[1] + D)],
         (6, 7): [(BOX[6][2] + g, YS[0] + D), (LANE, YS[0] + D), (LANE, YS[1] - D), (BOX[7][0] - g, YS[1] - D)],
         (9, 12): [(BOX[9][2] + g, YS[3]), (LANE2, YS[3]), (LANE2, YS[0]), (BOX[12][2] + g, YS[0])]}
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

ALT = ("Thirteen small boxes, one for each chapter of the book, with its number and a short title, in five labeled "
       "frames for the five parts. The box of Chapter 11, which has the milestone, is shaded. Part I is the first "
       "column, with 3 at the top, 1 in the middle and 2 below. Part II is the second column, with 5 at the top, 4 "
       "below it and 6 at the bottom. Part III is the third column, with 9 at the top, 8 in the middle and 7 below. "
       "Part IV is the upper part of the last column, with 11 above 10. Part V is a row at the bottom right, with 13 "
       "and 12. Arrows go from 1 up to 3 and down to 2, and from 2 right to 4. Arrows go from 4 up to 5 and down to "
       "6. An arrow goes from 3 between Parts I and II down to 5. Two arrows run between Parts II and III to 7, one "
       "from 5 down and one from 6 up. Arrows go from 7 up to 8 and on to 9, from 8 right to 11, from 7 right to 10, "
       "and from 10 up to 11 and down to 12. An arrow goes from 6 right to 13. A long arrow goes from 9 along the top "
       "and down the right side to 12.")


@figure("f8-front-chapter-graph", size=(FULL, 2.45), alt=ALT)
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
