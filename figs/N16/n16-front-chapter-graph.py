"""N16, front matter, fig:n16-chapter-graph. The twelve chapters of N16 in their five parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Systems", 2: "Recurrence", 3: "Ergodic theorems", 4: "Mixing", 5: "Invariant measures",
          6: "Continued fractions", 7: "Spectral theory", 8: "Entropy", 9: "Isomorphism", 10: "Decomposition",
          11: "Multiple recurrence", 12: "Amenable groups"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8, 9], "IV": [10, 11], "V": [12]}
MILESTONE = {1, 2, 3, 4, 10, 11}   # the chapters that lead to the milestone
# The chapters that each chapter uses, from docs/plan/66_n16.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1, 3], 5: [1, 3, 4], 6: [1, 3, 4], 7: [1, 4, 5], 8: [1, 2, 3, 5, 6], 9: [1, 4, 5, 7, 8],
        10: [1, 2, 3, 5, 7, 9], 11: [1, 2, 3, 4, 7, 10], 12: [1, 3, 4, 5]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (4, 6), (5, 7), (5, 8), (5, 12), (6, 8), (7, 9), (8, 9), (9, 10),
                  (10, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use. Remarks and examples
# that only name a result do not count. A section that the list does not name uses the section before it. The last
# sections of Chapters 5, 6, 8, 9, 11 and 12 are the Link sections, and no section names them.
SECTIONS = {1: 9, 2: 8, 3: 9, 4: 9, 5: 10, 6: 10, 7: 9, 8: 10, 9: 10, 10: 9, 11: 10, 12: 10}
SEC_USES = {
    (1, 1): [], (1, 3): [(1, 2)], (1, 4): [(1, 2)], (1, 5): [(1, 2)], (1, 6): [(1, 2), (1, 3), (1, 4)],
    (1, 7): [(1, 2)], (1, 8): [(1, 2), (1, 3), (1, 4)], (1, 9): [(1, 1), (1, 5)],
    (2, 1): [(1, 3)], (2, 2): [(1, 2)], (2, 3): [(2, 2), (1, 8)], (2, 4): [(2, 3)],
    (2, 5): [(1, 2), (2, 2)], (2, 6): [], (2, 7): [(2, 2), (2, 3)], (2, 8): [(2, 3), (2, 6)],
    (3, 1): [(1, 4), (1, 8)], (3, 2): [(1, 7), (1, 8), (3, 1)], (3, 3): [(3, 2), (2, 5)], (3, 4): [(1, 2)],
    (3, 5): [(3, 1), (3, 2), (3, 4)],
    (3, 6): [(3, 1), (3, 5), (1, 5), (1, 8)], (3, 7): [(3, 5)], (3, 8): [(3, 2), (3, 5)], (3, 9): [(3, 5), (3, 7)],
    (4, 1): [(1, 3), (1, 8)], (4, 2): [(4, 1), (3, 2), (1, 4)], (4, 3): [(4, 2)], (4, 4): [(4, 3), (1, 6)],
    (4, 5): [(4, 4), (1, 7)], (4, 6): [(4, 4)], (4, 7): [(4, 3), (4, 5)], (4, 8): [(4, 3), (4, 4)],
    (4, 9): [(4, 3), (4, 5)],
    (5, 1): [], (5, 2): [(1, 8), (3, 5)], (5, 3): [(5, 2), (3, 5), (1, 4)], (5, 4): [(5, 2), (5, 3), (4, 5)],
    (5, 5): [(5, 3), (5, 4), (1, 6)], (5, 6): [(5, 1), (5, 5)], (5, 7): [(5, 2), (5, 3)], (5, 8): [(5, 5), (5, 7)],
    (5, 9): [(5, 6), (5, 7)], (5, 10): [(5, 4)],
    (6, 1): [], (6, 3): [(6, 2), (1, 5), (1, 6)], (6, 4): [(6, 3), (4, 3), (3, 6)], (6, 5): [(6, 1), (6, 4), (3, 6)],
    (6, 6): [(6, 3), (4, 3)], (6, 7): [(6, 4), (6, 5)], (6, 8): [(6, 2), (6, 7)], (6, 9): [(6, 5), (6, 6)],
    (6, 10): [(6, 2)],
    (7, 1): [], (7, 2): [(1, 7), (4, 5)], (7, 3): [(7, 1), (7, 2)], (7, 5): [(7, 4), (4, 5)], (7, 6): [(7, 2), (5, 4), (1, 7)],
    (7, 7): [(7, 5), (7, 6)], (7, 8): [(7, 4), (4, 2)], (7, 9): [(7, 5), (5, 7)],
    (8, 1): [(1, 4)], (8, 3): [(8, 2), (1, 8), (3, 7)], (8, 5): [(8, 4), (1, 6), (2, 3)], (8, 6): [(8, 3), (3, 5)],
    (8, 7): [(8, 4), (8, 6), (1, 5), (6, 4)], (8, 8): [(8, 4), (8, 6), (2, 3)], (8, 9): [(8, 5), (5, 2)],
    (9, 1): [(8, 4)], (9, 2): [(9, 1), (7, 2), (1, 6), (1, 7)], (9, 4): [(9, 2), (9, 3), (8, 4), (5, 2)],
    (9, 5): [(9, 4), (5, 2)], (9, 6): [(9, 5), (8, 6)], (9, 8): [(9, 2), (8, 5), (4, 6)], (9, 9): [(9, 3), (9, 4)],
    (10, 1): [(1, 8)], (10, 2): [(10, 1), (1, 6)], (10, 4): [(10, 3), (3, 1), (3, 5)], (10, 5): [(10, 4), (5, 2)],
    (10, 6): [(10, 3)], (10, 7): [(10, 6), (9, 5), (7, 6)], (10, 8): [(10, 6)], (10, 9): [(10, 4), (2, 2)],
    (11, 1): [(3, 7)], (11, 2): [(11, 1), (1, 4)], (11, 3): [(11, 2), (10, 4), (4, 6)], (11, 4): [(11, 3), (7, 7)],
    (11, 5): [(11, 3), (10, 3)], (11, 6): [(11, 5), (10, 6), (10, 8)], (11, 7): [(11, 5), (10, 8), (2, 6)],
    (11, 8): [(11, 6), (11, 7)], (11, 9): [(11, 8)], (11, 10): [(11, 8)],
    (12, 1): [], (12, 2): [(12, 1), (1, 8), (4, 2)], (12, 4): [(12, 3)], (12, 5): [(12, 3), (12, 4), (5, 2)],
    (12, 6): [(12, 3), (3, 2)], (12, 7): [(12, 6), (3, 5)], (12, 8): [(12, 3), (4, 6)], (12, 9): [(12, 4), (12, 8)],
}
LINKS = {(5, 10), (6, 10), (8, 10), (9, 10), (11, 10), (12, 10)}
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
MILE = [(1, 1, 4), (1, 6, 8), (2, 6, 6), (3, 1, 2), (3, 4, 5), (3, 7, 7), (4, 1, 6), (10, 1, 4), (10, 6, 6), (10, 8, 8),
        (11, 1, 3), (11, 5, 8)]
PATHS = {
    "milestone": sections(*MILE),
    "N27": sections(1, 2, 3, 4, 5, 6, 8, (10, 1, 5)),
    "N43": sections(*MILE, (5, 1, 6), (7, 1, 7), 11, 12),
    "N37": sections(1, (2, 2, 2), (2, 5, 5), 3, (4, 1, 5), (5, 1, 6), (7, 1, 5), (12, 1, 3), (12, 6, 7)),
    "N45": sections(1, (2, 2, 2), (2, 5, 5), 3, 4, (5, 1, 7), 7, (8, 1, 4), (9, 1, 5), 10, 12),
    "N47": sections(1, (2, 2, 2), (2, 5, 5), 3, (4, 1, 5), (5, 1, 4), (7, 1, 5)),
    "numbers": sections((1, 1, 8), (2, 2, 2), (2, 5, 5), (3, 1, 6), (4, 1, 5), (5, 1, 6), 6),
    "entropy": sections((1, 1, 8), (2, 2, 3), (3, 1, 2), (3, 4, 7), (4, 1, 6), (5, 2, 2), (6, 1, 4), (7, 2, 2), 8, 9),
    "one semester": sections(1, (2, 1, 5), (3, 1, 7), (4, 1, 5), (5, 1, 6), (8, 1, 5)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Parts I, II and III are columns of
# three boxes. Part IV is above Part V in the last column.
W, H = 5.2, 1.0
XS = [2.75, 8.9, 15.05, 21.2]
YS = [0.8, 3.0, 5.2]
AT = {1: (XS[0], YS[2]), 2: (XS[0], YS[1]), 3: (XS[0], YS[0]), 4: (XS[1], YS[1]), 5: (XS[1], YS[0]),
      6: (XS[1], YS[2]), 7: (XS[2], YS[0]), 8: (XS[2], YS[2]), 9: (XS[2], YS[1]), 10: (XS[3], YS[1]),
      11: (XS[3], YS[2]), 12: (XS[3], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.65, 5.5, 6.7), "II": (6.15, -0.65, 11.65, 6.7), "III": (12.3, -0.65, 17.8, 6.7),
         "IV": (18.45, 2.38, 23.95, 6.7), "V": (18.45, -0.65, 23.95, 2.2)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LOW = -0.25                  # the height of the arrow from 5 to 12, below 7
GAP1, GAP2 = 5.825, 11.975   # the places of the arrows from 3 to 4 and from 5 to 8, between two parts
ROUTE = {(3, 4): [(BOX[3][2] + g, YS[0]), (GAP1, YS[0]), (GAP1, YS[1]), (BOX[4][0] - g, YS[1])],
         (5, 8): [(BOX[5][2] + g, YS[0] + 0.3), (GAP2, YS[0] + 0.3), (GAP2, YS[2] - 0.3),
                  (BOX[8][0] - g, YS[2] - 0.3)],
         (5, 12): [(AT[5][0], BOX[5][1] - g), (AT[5][0], LOW), (AT[12][0], LOW), (AT[12][0], BOX[12][1] - g)]}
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

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in five labeled "
       "frames for the five parts. The boxes of Chapters 1, 2, 3, 4, 10 and 11, which lead to the milestone, are "
       "shaded. Part I is a column with Chapters 1, 2 and 3 from top to bottom and an arrow from each to the next. "
       "Part II is a column with Chapter 6 at the top, 4 in the middle and 5 at the bottom, and arrows go from 4 up to"
       " 6 and down to 5. An arrow goes from 3 to 4. Part III is a column with Chapter 8 at the top, 9 in the middle "
       "and 7 at the bottom, and arrows go from 8 down to 9 and from 7 up to 9. Arrows go right from 6 to 8 and from 5"
       " to 7, and one goes from 5 up to 8. Part IV has Chapter 11 above Chapter 10, with an arrow right from 9 to 10 "
       "and one up from 10 to 11. Part V, below Part IV, has Chapter 12, and an arrow runs from 5 below 7 to 12.")


@figure("n16-front-chapter-graph", size=(FULL, 2.05), alt=ALT)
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
