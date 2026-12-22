"""A10, front matter, fig:a10-chapter-graph. The thirteen chapters of A10 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program has the list of the
sections that each section uses. It finds the uses between chapters from this list, checks that they form no cycle, and
draws only the arrows that do not follow from a chain of others (the transitive reduction). It checks that the drawn
arrows give back every use. It also checks the reading paths of the front matter section by section: each path contains
every section that its sections use. Last it checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Complexes", 2: "Long sequences", 3: "Resolutions", 4: "Derived functors", 5: "Ext and Tor",
          6: "Group cohomology", 7: "Lie, Hochschild", 8: "Spectral sequences", 9: "Double complexes",
          10: "Grothendieck", 11: "Triangles", 12: "Derived categories", 13: "RHom and tilting"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6, 7], "III": [8, 9, 10], "IV": [11, 12, 13]}
MILESTONE = {1, 2, 3, 4, 5, 6, 8, 9, 10}   # the chapters that hold the proof and the uses of the milestone

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it. The Link sections stand in LINKS, and only Link sections name them.
SECTIONS = {1: 8, 2: 7, 3: 8, 4: 8, 5: 9, 6: 9, 7: 9, 8: 6, 9: 7, 10: 8, 11: 7, 12: 8, 13: 8}
SEC_USES = {
    (2, 1): [(1, 2)], (2, 2): [(2, 1), (1, 3)], (2, 4): [(2, 2), (1, 4), (1, 5), (1, 6), (1, 8)],
    (2, 6): [(2, 5), (1, 7), (1, 8)], (2, 7): [(2, 4)],
    (3, 1): [(1, 2)], (3, 3): [(3, 2), (1, 4)], (3, 4): [(3, 3), (1, 3), (2, 2), (2, 4)],
    (3, 5): [(3, 2), (3, 3)],
    (3, 6): [(3, 5), (3, 3), (2, 4), (2, 6), (1, 8)], (3, 7): [(3, 4)], (3, 8): [(3, 5)],
    (4, 1): [(3, 1), (2, 2)], (4, 2): [(4, 1), (3, 3), (3, 4), (2, 2), (1, 4)],
    (4, 4): [(4, 2), (4, 3), (2, 4), (1, 5)],
    (4, 5): [(4, 3), (4, 4), (2, 2)], (4, 6): [(4, 2), (4, 3), (3, 5)], (4, 7): [(4, 6), (4, 4)],
    (4, 8): [(4, 7), (4, 5)],
    (5, 1): [(4, 1)], (5, 2): [(5, 1), (4, 2), (4, 4), (1, 8), (3, 7)],
    (5, 3): [(5, 2), (3, 5), (3, 6), (3, 7)],
    (5, 4): [(5, 3), (4, 2)], (5, 5): [(5, 4), (3, 6), (2, 5)], (5, 6): [(5, 3), (1, 7), (1, 8)],
    (5, 7): [(5, 3), (5, 5), (3, 7)],
    (5, 8): [(5, 6), (5, 7)], (5, 9): [(5, 3), (2, 2), (2, 3)],
    (6, 1): [(5, 4)], (6, 2): [(6, 1), (5, 2), (5, 3), (4, 3)], (6, 4): [(6, 2), (6, 3)], (6, 5): [(6, 4), (5, 4)],
    (6, 6): [(6, 5), (6, 2), (3, 2)], (6, 7): [(6, 6), (6, 3), (1, 7), (2, 7)], (6, 8): [(6, 7), (6, 4)],
    (6, 9): [(6, 8), (6, 5), (6, 3)],
    (7, 1): [(5, 4)], (7, 3): [(7, 2), (5, 6), (4, 2), (3, 3), (2, 2), (2, 7)], (7, 4): [(7, 3), (5, 4)],
    (7, 6): [(7, 1), (5, 3), (1, 8)], (7, 7): [(7, 6), (7, 4)],
    (7, 8): [(7, 6), (5, 6), (5, 7)], (7, 9): [(7, 5)],
    (8, 1): [(2, 2), (1, 6)], (8, 3): [(8, 2), (2, 3)], (8, 4): [(8, 2), (8, 3)],
    (9, 1): [(5, 2), (1, 8)], (9, 2): [(9, 1), (8, 3), (8, 4), (2, 2)], (9, 3): [(9, 2), (1, 8)],
    (9, 4): [(9, 3), (3, 6), (4, 4)], (9, 5): [(9, 3), (8, 5), (5, 2), (5, 3)],
    (9, 6): [(9, 3), (8, 5), (5, 9)], (9, 7): [(9, 3)],
    (10, 1): [(6, 3), (6, 5), (6, 7), (4, 1)], (10, 2): [(9, 3), (8, 5), (3, 6), (3, 4), (2, 2), (1, 8)],
    (10, 3): [(10, 2), (8, 5), (4, 4)],
    (10, 4): [(10, 3), (10, 1), (6, 6), (6, 2)], (10, 5): [(10, 4), (8, 6), (6, 3)],
    (10, 6): [(10, 4), (10, 5), (6, 2), (5, 2)],
    (10, 7): [(10, 3), (9, 4), (4, 7), (4, 8)], (10, 8): [(10, 4), (10, 5), (6, 9)],
    (11, 1): [(1, 5), (2, 6)], (11, 3): [(11, 2), (2, 5), (2, 6)], (11, 5): [(11, 1)],
    (11, 6): [(11, 5), (11, 4), (3, 6)], (11, 7): [(11, 4), (4, 5)],
    (12, 1): [(11, 1), (3, 3), (1, 5)], (12, 2): [(12, 1), (11, 6), (2, 5)], (12, 3): [(12, 2), (5, 5), (3, 6)],
    (12, 4): [(12, 3), (3, 6)], (12, 5): [(12, 4), (11, 7), (4, 5)],
    (12, 6): [(12, 5), (5, 7)],
    (12, 7): [(12, 6), (12, 3), (1, 6)], (12, 8): [(12, 6)],
    (13, 1): [(12, 6), (5, 7)], (13, 2): [(13, 1), (12, 4), (12, 5), (11, 4), (4, 4), (3, 6)],
    (13, 3): [(13, 2), (12, 7), (10, 3), (9, 2), (8, 4)], (13, 4): [(13, 2), (5, 2), (5, 3), (1, 7)],
    (13, 5): [(13, 4), (12, 8), (2, 5)], (13, 6): [(13, 3), (13, 4), (10, 7), (4, 7)], (13, 7): [(13, 5), (5, 4)],
    (13, 8): [(13, 7), (11, 7)],
}
LINKS = {(6, 8), (6, 9), (7, 9), (10, 8)}
assert all(x in LINKS for x, us in SEC_USES.items() if LINKS & set(us))   # only a Link section names a Link section
assert all(any((c, t) in LINKS for t in [s + 1]) or s == SECTIONS[c] for c, s in LINKS)   # they end their chapters


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


assert all(u < x and u in chapter(u[0]) for c in SECTIONS for x in chapter(c) for u in sec_uses(*x))   # no cycle
USES = {c: sorted({u for x in chapter(c) for u, _ in sec_uses(*x)} - {c}) for c in SECTIONS}
# The list of docs/plan/60_a10.md, Section 4.
assert USES == {1: [], 2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [1, 2, 3, 4, 5], 7: [1, 2, 3, 4, 5],
                8: [1, 2], 9: [1, 2, 3, 4, 5, 8], 10: [1, 2, 3, 4, 5, 6, 8, 9], 11: [1, 2, 3, 4], 12: [1, 2, 3, 4, 5, 11],
assert named(13, 8, 9, 10) == {3, 6}
                13: [1, 2, 3, 4, 5, 8, 9, 10, 11, 12]}


def named(c, *old):
    """The sections of chapter c that use one of the old chapters."""
    return {s for _, s in chapter(c) if any(u in old for u, _ in sec_uses(c, s))}


assert named(9, 3, 4, 5) == {1, 4, 5, 6} and named(10, 5, 6) == {1, 4, 5, 6, 8} and named(13, 8, 9, 10) == {3, 6}


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
FULL_REACH = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in FULL_REACH and (m, b) in FULL_REACH for m in TITLES))
assert ARROWS == [(1, 2), (2, 3), (2, 8), (3, 4), (4, 5), (4, 11), (5, 6), (5, 7), (5, 9), (5, 12), (6, 10), (8, 9),
                  (9, 10), (10, 13), (11, 12), (12, 13)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows


def sections(*items):
    """A path: whole chapters, and (chapter, first section, last section)."""
    out = set()
    for x in items:
        out |= chapter(x) if isinstance(x, int) else {(x[0], s) for s in range(x[1], x[2] + 1)}
    return out


PATHS = {
    "milestone": sections(1, 2, 3, 4, (5, 1, 4), (6, 1, 7), 8, (9, 1, 4), (10, 1, 6)),
    "algebraic geometry": sections(1, 2, 3, 4, 5, 8, 9, (10, 2, 3), (10, 7, 7), 11, 12, 13),
    "class field theory": sections(1, 2, 3, 4, 5, 6, 8, 9, 10),
    "quivers": sections(1, 2, 3, 4, 5, 11, 12, 13) - {(13, 3), (13, 6)},
    "Cohen-Macaulay rings": sections(1, 2, 3, 4, 5, 8, 9),
    "homotopy theory": sections(1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12),
    "one semester": sections(1, 2, 3, 4, (5, 1, 6), (6, 1, 6)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)
assert MILESTONE == {c for c, _ in PATHS["milestone"]}

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part III is the row at the top and
# Part IV the row at the bottom. Between them Part I is the square at the left and Part II is at the right.
W, H = 5.1, 1.0
XS = [3.55, 9.45, 15.85, 21.75]
YS = [0.7, 3.05, 4.85, 7.2]
AT = {1: (XS[0], YS[1]), 2: (XS[0], YS[2]), 3: (XS[1], YS[2]), 4: (XS[1], YS[1]), 5: (XS[2], YS[1]),
      6: (XS[3], YS[2]), 7: (XS[3], YS[1]), 8: (XS[1], YS[3]), 9: (XS[2], YS[3]), 10: (XS[3], YS[3]),
      11: (XS[1], YS[0]), 12: (XS[2], YS[0]), 13: (XS[3], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.6, 2.4, 12.4, 6.2), "II": (12.9, 2.4, 24.7, 6.2), "III": (6.5, 6.55, 24.7, 8.55),
         "IV": (6.5, 0.05, 24.7, 2.05)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
RIGHT = 25.2              # the column outside the frames, for the arrow from 10 to 13
UP5 = XS[2] - 0.2         # the column of the arrow from 5 to 9
ROUTE = {(2, 8): [(XS[0], BOX[2][3] + g), (XS[0], YS[3]), (BOX[8][0] - g, YS[3])],
         (5, 6): [(XS[2] + 1.2, BOX[5][3] + g), (XS[2] + 1.2, YS[2]), (BOX[6][0] - g, YS[2])],
         (5, 9): [(UP5, BOX[5][3] + g), (UP5, BOX[9][1] - g)],
         (10, 13): [(BOX[10][2] + g, YS[3]), (RIGHT, YS[3]), (RIGHT, YS[0]), (BOX[13][2] + g, YS[0])]}
for a, b in ARROWS:
    if (a, b) in ROUTE:
        continue
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:   # along a row, left to right
        ROUTE[a, b] = [(BOX[a][2] + g, ay), (BOX[b][0] - g, by)]
    else:          # along a column
        assert ax == bx, (a, b)
        ROUTE[a, b] = ([(ax, BOX[a][3] + g), (bx, BOX[b][1] - g)] if ay < by else
                       [(ax, BOX[a][1] - g), (bx, BOX[b][3] + g)])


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
CROSSINGS = {(e, f) for e in SEGS for f in SEGS if e < f and any(cross(*s, *t) for s in SEGS[e] for t in SEGS[f])}
assert not CROSSINGS

ALT = ("Thirteen small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts. The boxes of Chapters 1 to 6 and 8 to 10, which hold the proof and the uses of the "
       "milestone, are shaded. Part I is a square at the left, with arrows up from 1 to 2, right from 2 to 3 and down "
       "from 3 to 4. Part II is beside it, and an arrow runs right from 4 to 5. Two arrows go from 5 to 6 and from 5 "
       "to 7. Part III is a row at the top, with arrows from left to right through Chapters 8, 9 and 10. Part IV is a "
       "row at the bottom, with arrows from left to right through Chapters 11, 12 and 13. One arrow goes up from 2 "
       "to 8, and one goes down from 4 to 11. From Chapter 5 one arrow goes up to 9 and one goes down to 12. An arrow "
       "goes up from 6 to 10, and an arrow at the right side goes down from 10 to 13.")


@figure("a10-front-chapter-graph", size=(FULL, 2.35), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.35), f"Part {p}", pos="right", color="accent")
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
