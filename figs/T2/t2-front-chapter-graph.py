"""T2, front matter, fig:t2-chapter-graph. The eleven chapters of T2 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program has the list of the
sections that each section uses. It finds the uses between chapters from this list, checks that they form no cycle, and
draws only the arrows that do not follow from a chain of others (the transitive reduction). It checks that the drawn
arrows give back every use. It also checks the reading paths of the front matter section by section: each path contains
every section that its sections use, except for the sections that the path takes as given. Last it checks the drawing:
no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Number fields", 2: "Discriminant", 3: "Ideals", 4: "Ramification", 5: "Lattices", 6: "Class group",
          7: "Units", 8: "Quadratic", 9: "Cyclotomic", 10: "Zeta", 11: "p-adic"}
PARTS = {"I": [1, 2], "II": [3, 4], "III": [5, 6, 7], "IV": [8, 9, 10, 11]}
MILESTONE = {1, 2, 3, 4, 5, 6, 7, 10}   # the chapters that hold the proof of the milestone

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it. The Link sections stand in LINKS, and no section names them.
SECTIONS = {1: 7, 2: 8, 3: 8, 4: 10, 5: 9, 6: 8, 7: 8, 8: 10, 9: 10, 10: 10, 11: 9}
SEC_USES = {
    (1, 5): [(1, 3)], (1, 6): [(1, 4)],
    (2, 1): [(1, 5)], (2, 2): [(2, 1), (1, 3), (1, 4)], (2, 3): [(2, 2), (1, 5)], (2, 7): [(2, 3), (2, 5), (2, 6), (1, 4)],
    (2, 8): [(2, 5), (1, 4)],
    (3, 1): [(1, 1), (1, 3)], (3, 2): [(3, 1), (1, 5)], (3, 3): [(3, 2), (1, 5), (2, 2), (2, 6)], (3, 5): [(3, 4), (2, 3)],
    (3, 7): [(3, 5)], (3, 8): [(3, 5), (3, 7), (3, 1), (1, 7)],
    (4, 1): [(1, 3)], (4, 2): [(4, 1), (3, 3), (3, 7)], (4, 3): [(4, 2), (2, 5), (2, 6)], (4, 4): [(4, 3), (2, 6)],
    (4, 5): [(4, 2), (4, 3), (2, 3), (2, 6)], (4, 6): [(4, 5), (4, 3), (3, 3), (2, 4), (2, 8)],
    (4, 7): [(4, 2), (4, 3)],
    (4, 8): [(4, 7), (4, 3), (4, 5), (2, 5)], (4, 10): [(4, 2), (4, 6)],
    (5, 1): [(3, 3), (3, 5)], (5, 2): [(1, 4)], (5, 4): [(5, 2), (5, 3)],
    (5, 5): [(5, 2), (1, 4), (1, 5), (2, 3), (2, 6), (3, 3)], (5, 6): [(5, 3), (5, 5)],
    (5, 7): [(5, 3), (5, 5), (5, 6), (3, 3), (4, 5)],
    (5, 8): [(5, 3), (5, 5), (5, 6), (5, 7), (1, 4), (1, 6), (2, 3), (2, 5)], (5, 9): [(5, 2), (5, 3), (5, 5), (5, 7)],
    (6, 1): [(3, 3), (3, 5)], (6, 2): [(6, 1), (5, 7), (3, 2), (3, 3), (3, 5)], (6, 3): [(6, 2), (4, 3), (3, 3), (2, 6)],
    (6, 4): [(6, 3), (6, 2), (3, 4), (3, 5)], (6, 5): [(6, 2), (6, 3), (3, 5), (3, 2), (1, 3), (1, 7)],
    (6, 6): [(6, 3), (6, 2), (3, 7), (3, 2), (2, 8)], (6, 7): [(3, 2), (1, 5)], (6, 8): [(6, 6), (6, 2)],
    (7, 1): [(2, 2), (3, 2)], (7, 2): [(7, 1), (1, 4), (1, 6), (1, 7), (2, 2), (5, 2), (5, 5)], (7, 3): [(7, 2), (5, 6), (3, 3)],
    (7, 4): [(7, 3), (5, 2), (5, 7), (2, 5)], (7, 5): [(7, 4), (7, 3), (2, 5), (2, 6), (4, 3)],
    (7, 6): [(7, 4), (1, 4), (1, 6), (1, 7), (2, 6)], (7, 7): [(7, 3), (6, 2), (6, 6)],
    (7, 8): [(7, 3), (7, 5), (3, 3), (2, 2), (2, 5)],
    (8, 1): [(3, 3), (3, 5), (4, 3)], (8, 2): [(1, 3), (2, 2), (2, 3), (4, 3)], (8, 3): [(8, 2), (1, 7), (2, 2)],
    (8, 4): [(8, 2), (8, 3), (2, 3), (3, 3), (3, 4), (3, 5)], (8, 5): [(8, 4), (3, 3), (3, 4)],
    (8, 6): [(8, 2), (8, 4), (2, 2), (3, 3)],
    (8, 7): [(8, 2), (8, 3), (8, 4), (8, 5), (8, 6), (3, 2), (3, 3), (3, 5), (4, 3)],
    (8, 8): [(8, 7), (8, 4), (3, 3)], (8, 9): [(8, 2), (8, 4), (3, 4), (3, 5)], (8, 10): [(8, 4)],
    (9, 1): [(3, 1)], (9, 2): [(9, 1), (1, 7), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (4, 2), (4, 8)],
    (9, 3): [(9, 2), (4, 2), (4, 3), (4, 5), (4, 7), (4, 8)], (9, 4): [(9, 2), (1, 6), (1, 7)],
    (9, 5): [(9, 2), (9, 3), (3, 3), (3, 5), (3, 7), (4, 3), (4, 8)],
    (9, 6): [(9, 1), (9, 2), (9, 4), (9, 5), (3, 2)], (9, 7): [(9, 2), (9, 4), (9, 5), (9, 6)],
    (9, 8): [(9, 5), (9, 6), (9, 7)], (9, 9): [(9, 3), (9, 7), (3, 3)],
    (9, 10): [(9, 5), (9, 6), (9, 7), (9, 8), (9, 9)],
    (10, 1): [(3, 2), (3, 3)], (10, 2): [], (10, 3): [(5, 2), (5, 3)],
    (10, 4): [(10, 3), (3, 3), (4, 3), (5, 5), (6, 2), (7, 2), (7, 3), (7, 4)],
    (10, 5): [(10, 2), (10, 4), (3, 2), (3, 3)], (10, 6): [(10, 2), (10, 5), (9, 3)],
    (10, 7): [(10, 5), (10, 6), (8, 2)], (10, 8): [(10, 5), (10, 6), (4, 5), (4, 7)],
    (10, 9): [(10, 4), (10, 5)], (10, 10): [(10, 9)],
    (11, 5): [(11, 4), (3, 2), (3, 3), (8, 3)], (11, 6): [(11, 4), (8, 7)],
    (11, 7): [(11, 4), (11, 2), (1, 4), (2, 2), (3, 2), (4, 3)], (11, 8): [(11, 7), (4, 7)], (11, 9): [(11, 3)],
}
LINKS = {(4, 10), (5, 9), (6, 8), (8, 10), (10, 10), (11, 9)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(s == SECTIONS[c] for c, s in LINKS)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


assert all(u < x and u in chapter(u[0]) for c in SECTIONS for x in chapter(c) for u in sec_uses(*x))   # no cycle
USES = {c: sorted({u for x in chapter(c) for u, _ in sec_uses(*x)} - {c}) for c in SECTIONS}
# The list of docs/plan/58_t2.md, Section 4.
assert USES == {1: [], 2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [1, 2, 3, 4, 5], 7: [1, 2, 3, 4, 5, 6],
                8: [1, 2, 3, 4], 9: [1, 2, 3, 4], 10: [3, 4, 5, 6, 7, 8, 9], 11: [1, 2, 3, 4, 8]}


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
FULL_REACH = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in FULL_REACH and (m, b) in FULL_REACH for m in TITLES))
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (4, 8), (4, 9), (5, 6), (6, 7), (7, 10), (8, 10), (8, 11), (9, 10)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows


def sections(*items):
    """A path: whole chapters, and (chapter, first section, last section)."""
    out = set()
    for x in items:
        out |= chapter(x) if isinstance(x, int) else {(x[0], s) for s in range(x[1], x[2] + 1)}
    return out


PATHS = {
    "milestone": sections(1, 2, 3, 4, 5, 6, 7, (10, 1, 5)),
    "Fermat": sections(1, 2, 3, 4, (9, 1, 7)),
    "quadratic fields": sections(1, 2, 3, 4, 8, (10, 1, 1), (10, 7, 7)),
    "T5": sections(1, 2, 3, 4, 5, 6, 7, 8, 11),
    "T8": sections(1, 2, 3, 4, 5, 6, 7, 8, (11, 1, 7)),
    "one semester": sections(1, 2, 3, (4, 1, 5), 5, 6, 7),
}
GIVEN = {"quadratic fields": {(10, 5), (10, 6)}}   # the sections whose results a path takes as given, as its text says
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert missing == GIVEN.get(name, set()), (name, missing)
assert MILESTONE == {c for c, _ in PATHS["milestone"]}

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the left column and Part II
# the second. Part III is the row at the top, over the last three columns, and Part IV is the square below it.
W, H = 4.2, 1.0
XS = [2.45, 7.75, 13.45, 18.25, 23.05]
YS = [0.9, 2.9, 5.5]
AT = {1: (XS[0], YS[1]), 2: (XS[0], YS[2]), 3: (XS[1], YS[2]), 4: (XS[1], YS[1]), 5: (XS[2], YS[2]),
      6: (XS[3], YS[2]), 7: (XS[4], YS[2]), 8: (XS[2], YS[0]), 9: (XS[2], YS[1]), 10: (XS[4], YS[1]),
      11: (XS[4], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 2.2, 4.9, 7.0), "II": (5.3, 2.2, 10.2, 7.0), "III": (11.0, 4.75, 25.5, 7.0),
         "IV": (11.0, 0.15, 25.5, 4.35)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
GAP = (FRAME["II"][2] + FRAME["III"][0]) / 2   # the middle of the gap between the frames II and III
MID = XS[3]                                    # the column where the arrow from 8 to 10 turns up
ROUTE = {(4, 5): [(BOX[4][2] + g, YS[1] + 0.3), (GAP, YS[1] + 0.3), (GAP, YS[2]), (BOX[5][0] - g, YS[2])],
         (4, 9): [(BOX[4][2] + g, YS[1] - 0.1), (BOX[9][0] - g, YS[1] - 0.1)],
         (4, 8): [(AT[4][0], BOX[4][1] - g), (AT[4][0], YS[0]), (BOX[8][0] - g, YS[0])],
         (9, 10): [(BOX[9][2] + g, YS[1] + 0.2), (BOX[10][0] - g, YS[1] + 0.2)],
         (8, 10): [(BOX[8][2] + g, YS[0] + 0.2), (MID, YS[0] + 0.2), (MID, YS[1] - 0.2), (BOX[10][0] - g, YS[1] - 0.2)],
         (8, 11): [(BOX[8][2] + g, YS[0] - 0.2), (BOX[11][0] - g, YS[0] - 0.2)]}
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

ALT = ("Eleven small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts. The boxes of Chapters 1 to 7 and 10, which hold the proof of the milestone, are "
       "shaded. Part I is the left column, with an arrow up from Chapter 1 to Chapter 2. Part II is the next column, "
       "with an arrow down from Chapter 3 to Chapter 4. Part III is a row at the top right, with arrows from left to "
       "right through Chapters 5, 6 and 7. Part IV is below this row, with Chapter 9 above 8 at its left side and "
       "Chapter 10 above 11 at its right side. An arrow runs right from 2 to 3. Three arrows leave Chapter 4, one to "
       "5, one to 9 and one to 8. Three arrows reach Chapter 10, down from 7, right from 9 and one from 8. An arrow "
       "runs right from 8 to 11.")


@figure("t2-front-chapter-graph", size=(FULL, 1.95), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.35), f"Part {p}", pos="right", color="accent")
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
