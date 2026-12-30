"""F10, front matter, fig:f10-chapter-graph. The twelve chapters of F10 in their five parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. NAMED has
the sections that point to an earlier result only in an example, a remark, a question or a part that nothing later
needs, and a path can leave these out. Last it checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Varying sets", 2: "Sites", 3: "Sheaves", 4: "Giraud's theorem", 5: "Toposes", 6: "Internal logic",
          7: "Maps and points", 8: "Local operators", 9: "Cohen's topos", 10: "Theories", 11: "Effective topos",
          12: "Mathlib"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8], "IV": [9, 10], "V": [11, 12]}
MILESTONE = {9, 10}  # the chapters that have the milestone
# The chapters that each chapter uses, from the plan of the volume. A PR that adds a use to a chapter edits this list.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 3], 6: [1, 2, 3, 5], 7: [1, 2, 3, 4, 5], 8: [1, 2, 3, 5, 7],
        9: [1, 2, 3, 5, 6, 8], 10: [1, 2, 3, 4, 5, 6, 7], 11: [3, 5, 6, 8], 12: [1, 2, 3, 5, 7]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 5), (4, 7), (5, 6), (5, 7), (6, 9), (6, 10), (6, 11), (7, 8), (7, 10),
                  (7, 12), (8, 9), (8, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. An empty list says that the section needs nothing
# before it, and a section that the list does not name uses the section before it.
SECTIONS = {c: 9 for c in TITLES} | {12: 8}
SEC_USES = {
    (1, 6): [(1, 4)], (1, 7): [(1, 3), (1, 4)], (1, 8): [(1, 2)], (1, 9): [(1, 2)],
    (2, 1): [], (2, 2): [(1, 4), (2, 1)], (2, 5): [(1, 7), (2, 3)], (2, 6): [(2, 2), (2, 3), (2, 4)],
    (2, 8): [(2, 4), (2, 6), (2, 7)], (2, 9): [(2, 3)],
    (3, 1): [], (3, 2): [(2, 6), (3, 1)], (3, 4): [(1, 6), (3, 3)], (3, 5): [(3, 3), (3, 4)],
    (3, 6): [(1, 4), (2, 2), (3, 4)], (3, 7): [(1, 7), (3, 5), (3, 6)], (3, 8): [(2, 4), (3, 3), (3, 5)],
    (3, 9): [(2, 3), (3, 8)],
    (4, 1): [], (4, 2): [(3, 4), (3, 5), (3, 8), (4, 1)], (4, 3): [(3, 5), (4, 2)], (4, 5): [(2, 7), (4, 4)],
    (4, 7): [(1, 8), (4, 6)], (4, 8): [(2, 5), (4, 6)], (4, 9): [(4, 5)],
    (5, 1): [], (5, 2): [(1, 4), (3, 4), (3, 6), (3, 8), (5, 1)], (5, 3): [(1, 6), (5, 2)], (5, 5): [(5, 3), (5, 4)],
    (5, 6): [(5, 4), (5, 5)], (5, 7): [(1, 7), (5, 6)], (5, 8): [(1, 9), (3, 3), (5, 5), (5, 6)],
    (5, 9): [(5, 5), (5, 7), (5, 8)],
    (6, 1): [], (6, 2): [(5, 4), (5, 5), (5, 7)], (6, 3): [(1, 7), (2, 6), (3, 7), (6, 1), (6, 2)], (6, 4): [(6, 2)],
    (6, 5): [(5, 7), (6, 3), (6, 4)], (6, 6): [(5, 6), (6, 5)], (6, 7): [(5, 8), (6, 3), (6, 6)],
    (6, 9): [(5, 7), (6, 3), (6, 6)],
    (7, 1): [], (7, 2): [(1, 9), (3, 3), (3, 8), (4, 2), (5, 2)], (7, 3): [(1, 2), (3, 8), (5, 6), (7, 2)], (7, 5): [(2, 3), (3, 3), (7, 4)],
    (7, 6): [(7, 1), (7, 5)], (7, 7): [(2, 5), (7, 6)], (7, 8): [(7, 5), (7, 7)], (7, 9): [(4, 7), (5, 5), (7, 6)],
    (8, 1): [], (8, 2): [(1, 4), (5, 7), (8, 1)], (8, 3): [(2, 3), (2, 6), (3, 6), (8, 2)], (8, 4): [(5, 3), (8, 2)],
    (8, 5): [(5, 6), (8, 4)], (8, 6): [(3, 8), (7, 2), (8, 3), (8, 5)], (8, 7): [(7, 2), (8, 6)], (8, 8): [(2, 5), (5, 7), (8, 6)],
    (8, 9): [(2, 9), (8, 3), (8, 6), (8, 8)],
    (9, 1): [], (9, 2): [(5, 8), (5, 9), (6, 3)], (9, 3): [(1, 9), (2, 3), (3, 3), (5, 8), (6, 3), (6, 6), (8, 3), (8, 8), (9, 1)],
    (9, 4): [(6, 6), (9, 3)], (9, 5): [(9, 3), (9, 4)], (9, 6): [(6, 9), (9, 2), (9, 4), (9, 5)], (9, 7): [(9, 2), (9, 3), (9, 6)],
    (9, 8): [(5, 9), (6, 9), (9, 6)], (9, 9): [(9, 7), (9, 8)],
    (10, 1): [(1, 2), (3, 8), (7, 3)], (10, 2): [(5, 6), (6, 2), (6, 4), (7, 2)], (10, 3): [(3, 7), (3, 8), (6, 5), (10, 2)],
    (10, 5): [(2, 4), (2, 6), (2, 7), (7, 3), (7, 5), (10, 4)], (10, 6): [(3, 3), (7, 5), (10, 5)],
    (10, 7): [(2, 8), (4, 6), (10, 1), (10, 6)], (10, 8): [(7, 7), (7, 8), (10, 6)], (10, 9): [(3, 9), (10, 6), (10, 7)],
    (11, 1): [], (11, 4): [(5, 8), (11, 2), (11, 3)], (11, 5): [(5, 7), (6, 2), (6, 4), (11, 4)], (11, 6): [(6, 4), (11, 5)],
    (11, 7): [(5, 3), (6, 6), (8, 4), (8, 8), (11, 6)],
    (11, 8): [(3, 8), (5, 6), (8, 4), (8, 6), (8, 8), (11, 7)], (11, 9): [(5, 8), (6, 3), (11, 7), (11, 8)],
    (12, 1): [(2, 2)], (12, 2): [(2, 6), (12, 1)], (12, 3): [(3, 3), (12, 2)], (12, 4): [(1, 4), (3, 6), (5, 2), (12, 3)],
    (12, 5): [(7, 5), (7, 7), (12, 2)], (12, 6): [(3, 8), (7, 2), (7, 5), (12, 3), (12, 5)],
    (12, 7): [(12, s) for s in range(2, 7)], (12, 8): [],
}
# Results that a section names only in an example, a remark, a question or a part that nothing later needs. A reading
# path can leave these out. Section 5.6 takes only definitions from Sections 4.2 and 4.3.
NAMED = {(5, 6): [(4, 2), (4, 3), (4, 9)], (7, 2): [(7, 1)], (7, 5): [(4, 8)],
         (8, 8): [(8, 3)], (8, 9): [(7, 6), (7, 7)], (9, 6): [(4, 4)], (10, 8): [(8, 7), (8, 8)],
         (11, 4): [(4, 3)], (11, 8): [(4, 2)], (12, 6): [(4, 6)],
         (12, 7): [(1, 8), (2, 7), (2, 8), (4, 5), (4, 7), (6, 3), (6, 9), (7, 8), (8, 3), (8, 5), (9, 6), (9, 9),
                   (10, 6), (10, 8), (11, 7)],
         (12, 8): [(7, 9), (8, 6), (10, 9)]}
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
START = sections((1, 1, 7), (1, 9), (2, 1, 7), (3, 1, 8), (4, 1, 4), 5, (6, 1, 6), (6, 9))
COHEN = sections((8, 1, 6), (8, 8), 9)
SEMESTER = sections((1, 1, 7), (1, 9), (2, 1, 7), (3, 1, 8), (4, 1, 3), 5, (6, 1, 6), (7, 2))
PATHS = {
    "milestone": START | sections((7, 1, 5), (10, 1, 6)) | COHEN,
    "continuum hypothesis": START | sections((7, 2)) | COHEN,
    "logic and computation": sections((1, 1, 7), (1, 9), (2, 1, 6), (3, 1, 8), (4, 1, 3), 5, 6, (7, 2), (8, 1, 6), (8, 8), 11),
    "geometry": sections(1, 2, 3, 4, (5, 1, 8), 7),
    "F23": sections(1, 2, 3, 4, 5, 6, 7, 8, (12, 8)),
    "condensed sets": sections(1, 2, 3, 4, (5, 1, 6), (7, 1, 8), 12),
    "one semester, Chapter 9": SEMESTER | sections((6, 9)) | COHEN,
    "one semester, Chapter 10": SEMESTER | sections((7, 3, 5), (10, 1, 6)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the first column and Part II
# the second. Parts V, III and IV are the rows of the last two columns, from the top to the bottom.
W, H = 5.0, 1.0
XS = [2.75, 8.75, 14.75, 20.75]
YS = [1.0, 3.8, 6.6]
AT = {1: (XS[0], YS[0]), 2: (XS[0], YS[1]), 3: (XS[0], YS[2]), 4: (XS[1], YS[2]), 5: (XS[1], YS[1]), 6: (XS[1], YS[0]),
      7: (XS[2], YS[1]), 8: (XS[3], YS[1]), 9: (XS[3], YS[0]), 10: (XS[2], YS[0]), 11: (XS[3], YS[2]),
      12: (XS[2], YS[2])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 0.2, 5.5, 8.0), "II": (6.0, 0.2, 11.5, 8.0), "III": (12.0, 3.0, 23.5, 5.2),
         "IV": (12.0, 0.2, 23.5, 2.4), "V": (12.0, 5.8, 23.5, 8.0)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LANE1, LANE2 = 5.75, 11.75   # the lanes between the frames of Parts I and II, and between Part II and the rest
D = 0.22                     # 4 and 5 reach the box of 7 at two heights
LOW1, LOW2 = -0.2, -0.6      # the two lanes below the frames, for the arrows from 6 to 9 and to 11
RIGHT = 23.9                 # the lane on the right of all frames
ROUTE = {(3, 5): [(BOX[3][2] + g, YS[2] - D), (LANE1, YS[2] - D), (LANE1, YS[1]), (BOX[5][0] - g, YS[1])],
         (3, 4): [(BOX[3][2] + g, YS[2] + D), (BOX[4][0] - g, YS[2] + D)],
         (4, 7): [(BOX[4][2] + g, YS[2]), (LANE2, YS[2]), (LANE2, YS[1] + D), (BOX[7][0] - g, YS[1] + D)],
         (5, 7): [(BOX[5][2] + g, YS[1] - D), (BOX[7][0] - g, YS[1] - D)],
         (6, 9): [(XS[1] + 1, BOX[6][1] - g), (XS[1] + 1, LOW1), (XS[3], LOW1), (XS[3], BOX[9][1] - g)],
         (6, 11): [(XS[1] - 1, BOX[6][1] - g), (XS[1] - 1, LOW2), (RIGHT, LOW2), (RIGHT, YS[2]),
                   (BOX[11][2] + g, YS[2])]}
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
       "for the five parts. The boxes of Chapters 9 and 10, which have the milestone, are shaded. Part I is the first "
       "column, with 1 at the bottom, 2 in the middle and 3 at the top. Part II is the second column, with 4 at the "
       "top, 5 in the middle and 6 at the bottom. The other parts are rows on the right: Part V at the top with 12 and "
       "11, Part III in the middle with 7 and 8, and Part IV at the bottom with 10 and 9. Arrows go from 1 up to 2 and "
       "on to 3, from 3 right to 4 and down to 5, and from 5 down to 6 and right to 7. An arrow goes from 4 down to 7. "
       "Arrows go from 7 right to 8, up to 12 and down to 10, and from 8 up to 11 and down to 9. An arrow goes from 6 "
       "right to 10. Two arrows leave 6 below: one runs under the frames to 9, and one runs under them and up the "
       "right side to 11.")


@figure("f10-front-chapter-graph", size=(FULL, 2.45), alt=ALT)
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
