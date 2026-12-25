"""N20, front matter, fig:n20-chapter-graph. The twelve chapters of N20 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. NAMED has
the sections that name an earlier result only to compare with it, and a path can leave these out. Last it checks the
drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Coverings", 2: "Lipschitz maps", 3: "Area formulas", 4: "Rectifiable sets", 5: "Densities",
          6: "Finite perimeter", 7: "Isoperimetry", 8: "Currents", 9: "Compactness", 10: "Varifolds",
          11: "Regularity", 12: "Simons cone"}
PARTS = {"I": [1, 2, 3], "II": [4, 5], "III": [6, 7], "IV": [8, 9, 10, 11, 12]}
MILESTONE = {12}   # the chapter that has the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/73_n20.md, Sections 3 and 4.
USES = {3: [1, 2], 4: [1, 2, 3], 5: [1], 6: [1, 3, 4], 7: [1, 3, 6], 8: [1, 2, 4, 6], 9: [1, 2, 4, 6, 8],
        10: [1, 2, 3, 4], 11: [1, 3, 6, 10], 12: [3, 6, 11]}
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
assert ARROWS == [(1, 3), (1, 5), (2, 3), (3, 4), (4, 6), (4, 10), (6, 7), (6, 8), (6, 11), (8, 9), (10, 11),
                  (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections that a section uses. Each chapter has nine sections. A section that the list does not name uses no
# section of this book; most of these are the openings of the chapters.
SECTIONS = {c: 9 for c in TITLES}
SEC_USES = {
    (1, 4): [(1, 2), (1, 3)], (1, 6): [(1, 5)], (1, 7): [(1, 2), (1, 5), (1, 6)], (1, 8): [(1, 6)], (1, 9): [(1, 5)],
    (2, 4): [(2, 2), (2, 3)], (2, 6): [(2, 3), (2, 5)], (2, 7): [(2, 3)], (2, 9): [(2, 2)],
    (3, 3): [(1, 4), (2, 7), (3, 2)], (3, 4): [(3, 3)], (3, 5): [(1, 2), (1, 3)], (3, 6): [(2, 7), (3, 3), (3, 5)],
    (3, 7): [(3, 6)], (3, 8): [(3, 3), (3, 4)], (3, 9): [(3, 6)],
    (4, 2): [(2, 6), (3, 3)], (4, 3): [(1, 7), (1, 8), (4, 2)], (4, 4): [(3, 3), (3, 6), (4, 3)],
    (4, 5): [(1, 7), (1, 8), (2, 2), (4, 2), (4, 3)], (4, 6): [(3, 3), (4, 2)], (4, 7): [(1, 7), (3, 3), (4, 3)],
    (4, 8): [(4, 2)],
    (5, 2): [(1, 7)], (5, 3): [(1, 6), (1, 8), (5, 2)], (5, 4): [(5, 3)], (5, 5): [(5, 3)], (5, 6): [(1, 7), (1, 8)],
    (5, 7): [(1, 6), (5, 6)], (5, 8): [(5, 7)], (5, 9): [(5, 2)],
    (6, 2): [(1, 8), (3, 4)], (6, 3): [(6, 2)], (6, 4): [(3, 6), (6, 2), (6, 3)], (6, 5): [(6, 2), (6, 3)],
    (6, 6): [(1, 6), (3, 6), (6, 2), (6, 4), (6, 5)],
    (6, 7): [(1, 7), (1, 8), (4, 2), (4, 4), (4, 5), (6, 2), (6, 3), (6, 6)],
    (6, 8): [(1, 7), (6, 2), (6, 3), (6, 5), (6, 6), (6, 7)], (6, 9): [(6, 2), (6, 3)],
    (7, 1): [(6, 3), (6, 4)], (7, 2): [(1, 3), (1, 8), (6, 2)], (7, 3): [(6, 4), (7, 2)],
    (7, 4): [(3, 7), (6, 4), (7, 3)], (7, 5): [(6, 4), (6, 8), (7, 3)],
    (7, 6): [(3, 6), (3, 7), (6, 4), (7, 3), (7, 4), (7, 5)], (7, 7): [(1, 8), (6, 8), (7, 3)],
    (7, 8): [(6, 7), (7, 3)], (7, 9): [(7, 3), (7, 6)],
    (8, 3): [(1, 8), (8, 2)], (8, 4): [(2, 2), (8, 2), (8, 3)], (8, 5): [(6, 2), (6, 3), (8, 3)],
    (8, 6): [(2, 3), (4, 2), (4, 3), (4, 4), (8, 3), (8, 4), (8, 5)], (8, 7): [(4, 4), (8, 2), (8, 3), (8, 6)],
    (8, 8): [(6, 4), (8, 5), (8, 6)], (8, 9): [(8, 8)],
    (9, 2): [(6, 3), (8, 4), (8, 5), (8, 6), (8, 7)], (9, 3): [(6, 4), (8, 6), (8, 8), (9, 2)],
    (9, 4): [(1, 5), (1, 6), (1, 8), (4, 4), (6, 5), (8, 3), (8, 5), (8, 7)],
    (9, 5): [(1, 6), (1, 7), (2, 2), (4, 3), (8, 5), (9, 4)],
    (9, 6): [(1, 6), (1, 8), (6, 3), (8, 3), (8, 6), (8, 7), (9, 3), (9, 4), (9, 5)],
    (9, 7): [(8, 3), (8, 4), (8, 5), (8, 6), (9, 3), (9, 6)], (9, 8): [(8, 2), (8, 4), (9, 7)],
    (10, 2): [(1, 7), (1, 8), (2, 2), (3, 2), (4, 2), (4, 3), (4, 4)], (10, 3): [(1, 6), (1, 8), (10, 2)],
    (10, 4): [(1, 7), (10, 3)], (10, 5): [(1, 8), (4, 5), (10, 3), (10, 4)],
    (10, 6): [(2, 2), (4, 3), (10, 2), (10, 3), (10, 4), (10, 5)], (10, 7): [(1, 6), (10, 4), (10, 5), (10, 6)],
    (10, 8): [(1, 6), (10, 3), (10, 4), (10, 5), (10, 7)], (10, 9): [(10, 1)],
    (11, 2): [(1, 8), (6, 2), (6, 3), (6, 4), (6, 5), (6, 6), (6, 7), (6, 8)], (11, 3): [(3, 4), (6, 2), (11, 2)],
    (11, 4): [(6, 2), (6, 3), (6, 6), (6, 7), (6, 8), (10, 2), (10, 3), (10, 6), (10, 7), (11, 2), (11, 3)],
    (11, 5): [(1, 7), (6, 2), (6, 7), (10, 4), (11, 2), (11, 4)],
    (11, 6): [(1, 2), (1, 7), (6, 2), (6, 3), (11, 2), (11, 5)],
    (11, 7): [(11, 1), (11, 3), (11, 4), (11, 5), (11, 6)], (11, 8): [(6, 3), (6, 5), (6, 8), (10, 7), (11, 2)],
    (11, 9): [(6, 9), (11, 3)],
    (12, 1): [(3, 3)], (12, 2): [(3, 3), (6, 2), (11, 2), (11, 4), (12, 1)], (12, 4): [(12, 2), (12, 3)],
    (12, 5): [(11, 4), (11, 5), (11, 6), (11, 7), (12, 2), (12, 4)],
    (12, 6): [(6, 2), (11, 6), (12, 1), (12, 2), (12, 5)], (12, 7): [(11, 3), (11, 5), (12, 3), (12, 4), (12, 5)],
    (12, 8): [(12, 2), (12, 5), (12, 6), (12, 7)], (12, 9): [(12, 1), (12, 2), (12, 6)],
}
# Results that a section names only to compare with them or in an example.
NAMED = {(5, 2): [(4, 3)], (5, 3): [(4, 3), (4, 5)], (5, 5): [(3, 4), (4, 3)], (5, 7): [(4, 6)],
         (10, 4): [(4, 2)],
         (11, 2): [(10, 2)], (11, 3): [(6, 9)], (11, 4): [(11, 1)], (11, 5): [(11, 1)],
         (6, 2): [(6, 1)], (6, 9): [(6, 1)]}
for uses in (SEC_USES, NAMED):   # every section uses and names only sections before it
    assert all(u < x and x[1] <= SECTIONS[x[0]] and u[1] <= SECTIONS[u[0]] for x, us in uses.items() for u in us)
# The sections of a chapter use exactly the chapters that the chapter uses.
for c in SECTIONS:
    assert {u for s in range(1, SECTIONS[c] + 1) for u, _ in SEC_USES.get((c, s), [])} - {c} == set(USES.get(c, [])), c


def sections(*parts):
    """The sections named by whole chapters, by (chapter, section) pairs and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        c, first, last = (p, 1, SECTIONS[p]) if isinstance(p, int) else (p[0], p[1], p[-1])
        out |= {(c, s) for s in range(first, last + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
CORE = sections((1, 2, 8), (2, 2, 3), (2, 5, 7), (3, 2, 6), (4, 2, 5))   # Chapters 1 to 4, as far as most paths need
MAIN = CORE | sections((6, 2, 9), (10, 2, 7), (11, 1, 7), (12, 1, 5))
PATHS = {
    "milestone and N33": MAIN,
    "N34 and G44": MAIN | sections(8, 9),
    "isoperimetric inequality and N46": CORE | sections((3, 7), 6, 7),
    "dimension and N52": sections(1, 2, 3, 4, 5),
    "currents": CORE | sections((6, 2, 5), 8, 9),
    "one semester": sections((1, 1, 8), (2, 1, 7), (3, 1, 7), (4, 1, 5), 6, (7, 1, 5)),
}
assert len(MAIN) == 47
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES.get(x, []) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the top row. Part II is
# below its left half, with Part III on its right. Part IV has the two lowest rows, on the right.
W, H = 5.0, 1.0
XS = [2.85, 8.75, 14.65, 20.75]
YS = [1.2, 3.8, 6.4, 9.0]
AT = {1: (XS[0], YS[3]), 3: (XS[1], YS[3]), 2: (XS[2], YS[3]), 5: (XS[0], YS[2]), 4: (XS[1], YS[2]),
      6: (XS[2], YS[2]), 7: (XS[3], YS[2]), 10: (XS[1], YS[1]), 11: (XS[2], YS[1]), 8: (XS[3], YS[1]),
      12: (XS[2], YS[0]), 9: (XS[3], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 8.2, 17.5, 10.4), "II": (0.0, 5.6, 11.6, 7.8), "III": (11.8, 5.6, 23.6, 7.8),
         "IV": (5.9, 0.4, 23.6, 5.2)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away. The arrow from 6 to
# 8 turns between the frames.
g = 0.08
MID = 5.4   # the height of the arrow from 6 to 8 between the frames
ROUTE = {(6, 8): [(XS[2] + 1.5, BOX[6][1] - g), (XS[2] + 1.5, MID), (XS[3], MID), (XS[3], BOX[8][3] + g)]}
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
       "frames for the four parts. The box of Chapter 12, which has the milestone, is shaded. Part I is the top row, "
       "with 1, 3 and 2 from left to right and arrows from 1 and from 2 to 3. Part II is below it on the left, with "
       "5 and 4 from left to right. Part III is to the right of Part II, with an arrow from 6 right to 7. Part IV has "
       "two rows at the bottom right, with 10, 11 and 8 above and 12 and 9 below. In it arrows go from 10 right to "
       "11, from 11 down to 12 and from 8 down to 9. Between the parts, arrows go from 1 down to 5, from 3 down "
       "to 4, from 4 right to 6 and down to 10, from 6 down to 11, and from 6 down and right to 8.")


@figure("n20-front-chapter-graph", size=(FULL, 2.8), alt=ALT)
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
