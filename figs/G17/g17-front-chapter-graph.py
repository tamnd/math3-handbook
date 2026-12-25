"""G17, front matter, fig:g17-chapter-graph. The eleven chapters of G17 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses of the
chapters from the uses of their sections below, and it draws only the arrows that do not follow from a chain of others
(the transitive reduction). It checks that the drawn arrows give back every use. It also checks the reading paths of
the front matter section by section: each path contains every section that its sections use. Last it checks the
drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Cayley graphs", 2: "Quasi-isometry", 3: "Growth", 4: "Hyperbolic", 5: "Ends", 6: "Trees",
          7: "Amenable", 8: "Property (T)", 9: "CAT(0)", 10: "Surfaces", 11: "Cubes"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8], "IV": [9, 10, 11]}
MILESTONE = {1, 2, 3}   # the chapters that hold the proof of the milestone
# The chapters that each chapter uses, from docs/plan/71_g17.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2], 5: [1, 2], 6: [1, 5], 7: [1, 2, 3], 8: [1, 3, 6, 7], 9: [1, 2],
        10: [1, 2, 4, 6], 11: [1, 2, 4, 9]}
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
assert ARROWS == [(1, 2), (2, 3), (2, 4), (2, 5), (2, 9), (3, 7), (4, 10), (4, 11), (5, 6), (6, 8), (6, 10), (7, 8),
                  (9, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses in its definitions and proofs. A section that the
# list does not name uses the section before it.
SECTIONS = {1: 9, 2: 8, 3: 9, 4: 9, 5: 8, 6: 9, 7: 9, 8: 8, 9: 9, 10: 9, 11: 8}
SEC_USES = {
    (1, 3): [(1, 2)], (1, 4): [(1, 3)], (1, 6): [(1, 2), (1, 4)], (1, 7): [(1, 2), (1, 3)], (1, 8): [(1, 2), (1, 6)],
    (1, 9): [(1, 2), (1, 7)],
    (2, 1): [(1, 1), (1, 3)], (2, 2): [(2, 1), (1, 2), (1, 6)], (2, 3): [(2, 2), (1, 3)],
    (2, 5): [(2, 2), (2, 3), (1, 4), (1, 5)], (2, 6): [(2, 2)], (2, 7): [(2, 2)], (2, 8): [(2, 4), (2, 5), (2, 7)],
    (3, 1): [(1, 1), (1, 7)], (3, 2): [(3, 1), (2, 2)], (3, 3): [(3, 2), (1, 6), (1, 7)],
    (3, 4): [(3, 3), (1, 6), (1, 7)], (3, 5): [(3, 2)], (3, 7): [(3, 2), (1, 6)],
    (3, 8): [(3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (2, 2)], (3, 9): [(3, 2), (1, 6), (2, 2)],
    (4, 1): [(1, 3)], (4, 3): [(4, 2), (2, 2), (2, 6)], (4, 4): [(4, 3), (1, 4), (1, 5), (2, 5)],
    (4, 5): [(4, 3), (4, 4), (2, 6)], (4, 6): [(4, 3), (4, 5)], (4, 7): [(4, 3), (4, 6), (2, 4)],
    (4, 8): [(4, 3), (4, 4), (1, 4)], (4, 9): [(4, 2), (4, 4), (2, 4)],
    (5, 1): [(1, 3)], (5, 2): [(5, 1), (2, 2), (2, 3)], (5, 4): [(5, 3), (1, 6)], (5, 5): [(5, 2)],
    (5, 7): [(5, 3), (5, 6)], (5, 8): [(5, 2), (5, 7), (1, 4)],
    (6, 1): [(1, 3)], (6, 3): [(6, 2), (1, 7), (1, 8)], (6, 4): [(6, 2), (6, 3)], (6, 5): [(6, 1), (6, 4)],
    (6, 6): [(6, 5), (1, 6)], (6, 7): [(6, 5), (5, 2), (5, 3), (5, 4), (5, 7)], (6, 8): [(6, 5)],
    (6, 9): [(6, 2), (6, 3)],
    (7, 1): [(1, 1), (1, 3)], (7, 2): [(7, 1), (2, 2), (3, 2)], (7, 5): [(7, 2), (7, 3), (1, 6), (3, 9)],
    (7, 6): [(7, 2), (3, 5)], (7, 8): [(7, 4), (7, 5)], (7, 9): [(7, 6), (7, 7)],
    (8, 1): [(1, 2)], (8, 3): [(8, 2), (7, 3)], (8, 4): [(8, 2), (8, 3), (6, 6), (6, 8)], (8, 5): [(8, 2), (1, 4)],
    (8, 6): [(8, 2), (8, 3), (8, 4)],
    (8, 7): [(8, 3), (8, 5), (8, 6), (7, 2), (3, 5)], (8, 8): [(8, 2), (8, 5)],
    (9, 1): [(1, 3)], (9, 3): [(9, 2), (2, 3)], (9, 4): [(9, 2), (1, 4)], (9, 5): [(9, 2), (9, 3), (2, 3)],
    (9, 7): [(9, 3), (9, 5), (9, 6)], (9, 8): [(9, 5), (9, 7), (1, 6), (1, 7)], (9, 9): [(9, 3), (9, 4)],
    (10, 2): [(10, 1), (2, 4)], (10, 5): [(10, 4), (6, 6)], (10, 6): [(10, 5), (6, 6)],
    (10, 7): [(10, 4), (10, 6), (1, 8)],
    (10, 8): [(10, 2), (10, 3), (10, 4), (10, 5), (4, 2), (4, 3), (4, 5)], (10, 9): [(10, 3), (10, 4), (10, 7)],
    (11, 2): [(11, 1), (9, 4)], (11, 4): [(11, 2), (11, 3), (1, 4), (2, 3), (9, 5), (9, 7)],
    (11, 5): [(11, 3), (11, 4), (9, 4)],
    (11, 6): [(11, 5), (1, 6), (1, 8)], (11, 7): [(11, 6), (4, 3), (9, 8)], (11, 8): [(11, 4), (11, 6)],
}
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


assert all(x in chapter(x[0]) for y, us in SEC_USES.items() for x in [y, *us])   # each named section is there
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
    "milestone": sections((1, 1, 4), (1, 6, 7), (2, 1, 2), (3, 1, 8)),
    "A25": sections(1, 2, 4, 5, 6, 9, 11),
    "G18": sections(1, 2, 4, 5, 6, 10),
    "G30": sections(1, 2, 3, (5, 1, 7), (6, 1, 8), 7, 8, 9),
    "G33": sections(1, 2, (4, 1, 6), (6, 1, 6), 10),
    "trees": sections(1, 2, 5, 6),
    "analysis": sections((1, 1, 4), (1, 6, 8), (2, 1, 2), (3, 1, 5), (3, 9, 9), 7, (6, 1, 6), (6, 8, 8), 8),
    "one semester": sections(1, (2, 1, 6), (3, 1, 4), (3, 9, 9), (4, 1, 6), (5, 1, 4), (6, 1, 6), (7, 1, 5)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, sorted(missing))

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the left column and is read
# from the bottom to the top. To its right are Part III above, Part II in the middle and Part IV below. Two arrows
# leave the right side of Chapter 2 below its middle and run down in the gap beside Part I.
W, H = 4.7, 1.0
C1, C2, C3, C4 = 2.6, 9.2, 15.0, 20.8
R1, R2, R3, R4 = 0.7, 3.2, 5.1, 7.7
AT = {1: (C1, R2), 2: (C1, R3), 3: (C1, R4), 4: (C2, R2), 5: (C2, R3), 6: (C4, R3), 7: (C2, R4), 8: (C4, R4),
      9: (C2, R1), 10: (C4, R1), 11: (C3, R1)}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 2.45, 5.2, 9.1), "II": (6.6, 2.45, 23.4, 6.5), "III": (6.6, 6.95, 23.4, 9.1),
         "IV": (6.6, -0.05, 23.4, 2.1)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
M0, M1 = 5.65, 6.15   # the two vertical lines in the gap between Part I and the other parts
ROUTE = {(2, 4): [(BOX[2][2] + g, R3 - 0.2), (M1, R3 - 0.2), (M1, R2), (BOX[4][0] - g, R2)],
         (2, 9): [(BOX[2][2] + g, R3 - 0.4), (M0, R3 - 0.4), (M0, R1), (BOX[9][0] - g, R1)],
         (4, 10): [(BOX[4][2] + g, R2 + 0.15), (C4 - 1, R2 + 0.15), (C4 - 1, BOX[10][3] + g)],
         (4, 11): [(BOX[4][2] + g, R2 - 0.15), (C3, R2 - 0.15), (C3, BOX[11][3] + g)],
         (6, 10): [(C4 + 1, BOX[6][1] - g), (C4 + 1, BOX[10][3] + g)]}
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

ALT = ("Eleven small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts. The boxes of Chapters 1 to 3, which hold the proof of the milestone, are shaded. "
       "Part I is the left column, with Chapter 1 at the bottom, Chapter 2 above it and Chapter 3 at the top, and "
       "arrows go up from 1 to 2 and from 2 to 3. Part III is at the top right, with Chapter 7 on the left and "
       "Chapter 8 on the right. An arrow goes right from 3 to 7 and one from 7 to 8. Part II is in the middle, with "
       "Chapter 5 on the left, Chapter 6 on the right and Chapter 4 below 5. An arrow goes right from 2 to 5 and one "
       "from 5 to 6, and one goes up from 6 to 8. Part IV is below, with Chapters 9, 11 and 10 from left to right, "
       "and an arrow from 9 to 11. Two arrows run down from Chapter 2 beside Part I: to 4 and to 9. "
       "Two arrows leave Chapter 4 to the right and run down: to 11 and to 10. An arrow goes down from 6 to 10.")


@figure("g17-front-chapter-graph", size=(FULL, 2.55), alt=ALT)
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
