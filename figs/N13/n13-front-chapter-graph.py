"""N13, front matter, fig:n13-chapter-graph. The twelve chapters of N13 in their five parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Maximal function", 2: "Interpolation", 3: "Hilbert transform", 4: "Singular integrals",
          5: "Littlewood-Paley", 6: "Multipliers", 7: "BMO", 8: "Hardy spaces", 9: "Weights", 10: "Oscillation",
          11: "Restriction", 12: "Kakeya sets"}
PARTS = {"I": [1, 2], "II": [3, 4], "III": [5, 6], "IV": [7, 8, 9], "V": [10, 11, 12]}
MILESTONE = {1, 2, 3, 4}   # the chapters that lead to the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/63_n13.md, Sections 3 and 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [2, 3, 4, 5], 7: [1, 2, 3, 4, 5], 8: [1, 2, 3, 4, 7],
        9: [1, 2, 3, 4, 5, 7], 10: [1, 2, 5], 11: [2, 10], 12: [1, 2, 3, 5, 6, 11]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (5, 7), (5, 10), (6, 12), (7, 8), (7, 9), (10, 11), (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it. The last sections 3.10, 4.10, 9.10 and 12.10 are the Link sections, and no section names them.
SECTIONS = {1: 9, 2: 9, 3: 10, 4: 10, 5: 9, 6: 9, 7: 9, 8: 9, 9: 10, 10: 9, 11: 9, 12: 10}
SEC_USES = {
    (1, 4): [(1, 2)], (1, 5): [(1, 1)], (1, 6): [(1, 2), (1, 4)], (1, 7): [(1, 1)], (1, 8): [(1, 1)],
    (1, 9): [(1, 2), (1, 4)],
    (2, 1): [(1, 3)], (2, 3): [(2, 1), (2, 2)], (2, 5): [(2, 1), (1, 3)], (2, 7): [(2, 5), (1, 3)], (2, 8): [(2, 3)],
    (2, 9): [(2, 4)],
    (3, 2): [(3, 1), (2, 3)], (3, 3): [(3, 1), (1, 3), (1, 4)], (3, 4): [(3, 3), (2, 6)],
    (3, 5): [(3, 2), (3, 3), (1, 3), (1, 8)], (3, 6): [(3, 2), (3, 5), (1, 3)], (3, 7): [(3, 1)],
    (3, 8): [(3, 2), (2, 4)], (3, 9): [(3, 4)], (3, 10): [(3, 6)],
    (4, 1): [(3, 1)], (4, 2): [(1, 2)], (4, 3): [(4, 1), (4, 2), (1, 3), (2, 5)], (4, 5): [(4, 1), (4, 4), (3, 2)],
    (4, 7): [(4, 4), (3, 5)], (4, 8): [(4, 4)], (4, 9): [(4, 2), (4, 6)], (4, 10): [(4, 2), (4, 5)],
    (5, 3): [(5, 1), (4, 8), (1, 8)], (5, 4): [(5, 2), (5, 3), (3, 2)], (5, 5): [(1, 6), (2, 5), (4, 2)],
    (5, 6): [(5, 3), (4, 8), (1, 8)], (5, 7): [(5, 3), (2, 4)], (5, 8): [(5, 2), (5, 3), (5, 4), (1, 8), (3, 6)],
    (5, 9): [(5, 3), (5, 7)],
    (6, 1): [(3, 2)], (6, 2): [(6, 1), (2, 3)], (6, 3): [(6, 2), (3, 2)], (6, 4): [(6, 3), (5, 4)],
    (6, 5): [(6, 2), (4, 3), (5, 3)], (6, 7): [(6, 4), (5, 2), (5, 4)], (6, 8): [(6, 2), (6, 3), (3, 6)],
    (6, 9): [(6, 2), (2, 9)],
    (7, 1): [(3, 1)], (7, 3): [(7, 2), (4, 2)], (7, 4): [(7, 2), (4, 3)], (7, 5): [(7, 2), (7, 4), (1, 2), (2, 5)],
    (7, 6): [(7, 3), (1, 8), (5, 6)], (7, 7): [(7, 6), (5, 3)], (7, 8): [(7, 3), (7, 5), (3, 1), (4, 3)],
    (7, 9): [(7, 3)],
    (8, 1): [(3, 1)], (8, 3): [(8, 2), (4, 3)], (8, 4): [(8, 2), (1, 8), (4, 2)],
    (8, 5): [(8, 3), (8, 4), (1, 8), (4, 6)], (8, 6): [(8, 2), (7, 3)], (8, 7): [(8, 4), (1, 8)],
    (8, 8): [(8, 2), (4, 2), (1, 3), (2, 5)], (8, 9): [(8, 1), (8, 2)],
    (9, 1): [(1, 3)], (9, 2): [(9, 1), (1, 3)], (9, 3): [(9, 2), (1, 6)], (9, 4): [(9, 3), (2, 5), (4, 2)],
    (9, 5): [(9, 4), (7, 3)], (9, 6): [(9, 4), (3, 1), (4, 7)], (9, 7): [(9, 4), (9, 5), (5, 5)],
    (9, 8): [(9, 4), (1, 2), (1, 5)], (9, 10): [(9, 6), (9, 8)],
    (10, 3): [(10, 1)], (10, 4): [(10, 2), (10, 3)], (10, 6): [(10, 2), (10, 5)], (10, 8): [(10, 2)],
    (10, 9): [(10, 6), (1, 8), (2, 5), (5, 3)],
    (11, 4): [(11, 2), (11, 3), (2, 3), (2, 7), (10, 6)], (11, 5): [(11, 2), (11, 4), (2, 7)],
    (11, 6): [(11, 2), (2, 3), (2, 7)], (11, 7): [(11, 4), (10, 6)], (11, 8): [(11, 3), (11, 7)],
    (11, 9): [(11, 2), (11, 8)],
    (12, 4): [(12, 3), (1, 7)], (12, 5): [(12, 4), (2, 5)], (12, 6): [(12, 3), (12, 5)],
    (12, 7): [(12, 2), (3, 1), (5, 2), (6, 2), (6, 3)], (12, 8): [(12, 5), (12, 6), (11, 3)], (12, 9): [(12, 2)],
    (12, 10): [(12, 8)],
}
LINKS = {(3, 10), (4, 10), (9, 10), (12, 10)}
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
    "milestone": sections((1, 1, 4), (2, 1, 5), (3, 1, 3), (4, 1, 6)),
    "N22": sections(1, 2, (3, 1, 6), 4, 5, (6, 1, 6), (10, 1, 6), (11, 1, 5)),
    "N19": sections(1, 2, (3, 1, 6), 4, 5, (6, 1, 6), (7, 1, 4), (10, 1, 8)),
    "N29, N32 and N37": sections(1, 2, 3, 4, 5, 7, 8, 9),
    "N36 and T19": sections(1, 2, (3, 1, 2), (4, 1, 4), (4, 8, 8), (5, 1, 5), (6, 1, 3), 10, 11, 12),
    "one semester": sections(1, 2, 3, 4, (5, 1, 4), (6, 1, 6), (7, 1, 5)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Parts I, II and III stand side by side
# in two rows, Part IV is the row above them, and Part V is the column on the right. The arrow from 7 to 9 runs below
# Chapter 8, and the arrow from 5 to 10 runs up between Part III and Part V.
W, H = 5.05, 1.0
XS = [2.75, 8.9, 15.05, 21.4]
YS = [0.8, 3.0, 6.9]
AT = {1: (XS[0], YS[1]), 2: (XS[0], YS[0]), 3: (XS[1], YS[0]), 4: (XS[1], YS[1]), 5: (XS[2], YS[1]),
      6: (XS[2], YS[0]), 7: (XS[2], YS[2]), 8: (XS[1], YS[2]), 9: (XS[0], YS[2]), 10: (XS[3], YS[2]),
      11: (XS[3], YS[1]), 12: (XS[3], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.1, 5.5, 4.5), "II": (6.15, -0.1, 11.65, 4.5), "III": (12.3, -0.1, 17.8, 4.5),
         "IV": (0.0, 5.3, 17.8, 8.4), "V": (18.65, -0.1, 24.15, 8.4)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LOW, GAP = 5.8, 18.22   # the height of the arrow from 7 to 9 below 8, and the place of the arrow from 5 to 10
ROUTE = {(7, 9): [(AT[7][0] - 1.4, BOX[7][1] - g), (AT[7][0] - 1.4, LOW), (AT[9][0], LOW), (AT[9][0], BOX[9][1] - g)],
         (5, 10): [(BOX[5][2] + g, YS[1]), (GAP, YS[1]), (GAP, YS[2]), (BOX[10][0] - g, YS[2])]}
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

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in five labeled frames "
       "for the five parts. The boxes of Chapters 1 to 4, which lead to the milestone, are shaded. Parts I, II and III "
       "stand side by side in two rows. Part I has Chapter 1 above Chapter 2, with an arrow down from 1 to 2. Part II has "
       "Chapter 3 at the bottom and Chapter 4 above it, with an arrow up from 3 to 4. Part III has Chapter 5 above "
       "Chapter 6, with an arrow down from 5 to 6. An arrow runs to the right from 2 to 3 in the lower row and from 4 to "
       "5 in the upper row. Part IV is a row above these three parts, with Chapters 9, 8 and 7 from left to right. An "
       "arrow goes up from 5 to 7, one goes left from 7 to 8, and one goes from 7 below 8 to 9. Part V is a column on the "
       "right, with Chapter 10 at the top, 11 in the middle and 12 at the bottom, and arrows down from 10 to 11 and from "
       "11 to 12. An arrow goes right and up from 5 to 10, and one goes right from 6 to 12.")


@figure("n13-front-chapter-graph", size=(FULL, 2.3), alt=ALT)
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
