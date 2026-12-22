"""N9, front matter, fig:n9-chapter-graph. The eleven chapters of N9 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and exactly one pair of arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Classification", 2: "Characteristics", 3: "Laplace", 4: "Green, Poisson", 5: "Heat", 6: "Waves",
          7: "Eigenfunctions", 8: "Energy", 9: "Hamilton-Jacobi", 10: "Shocks", 11: "Transforms"}
PARTS = {"I": [1, 2], "II": [3, 4, 5, 6], "III": [7, 8], "IV": [9, 10, 11]}
MILESTONE = {3, 4, 5, 6, 8}   # the chapters that hold the proof of the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/55_n9.md, Sections 3 and 4.
USES = {2: [1], 3: [1], 4: [3], 5: [1, 3], 6: [1, 2, 3, 5], 7: [1, 3, 4, 5], 8: [1, 3, 5, 6, 7], 9: [1, 2],
        10: [2, 5, 9], 11: [3, 4, 5, 6]}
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
assert ARROWS == [(1, 2), (1, 3), (2, 6), (2, 9), (3, 4), (3, 5), (4, 7), (4, 11), (5, 6), (5, 7), (5, 10), (6, 8),
                  (6, 11), (7, 8), (9, 10)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows
assert {a for a, b in FULL_REACH if b == 8} == set(range(1, 8))   # as the caption says

# The sections of each chapter, and the sections that a section uses. A whole number in a list stands for a whole
# chapter. A section that the list does not name uses the section before it. The last sections 2.9, 3.10, 4.9, 5.10,
# 8.10 and 9.10 are the Link sections, and no section names them.
SECTIONS = {1: 8, 2: 9, 3: 10, 4: 9, 5: 10, 6: 9, 7: 9, 8: 10, 9: 10, 10: 9, 11: 8}
SEC_USES = {
    (1, 5): [(1, 2), (1, 3)], (1, 6): [(1, 4), (1, 5)], (1, 8): [(1, 4), (1, 5)],
    (2, 1): [(1, 2)], (2, 3): [(2, 2), (1, 5)], (2, 5): [(2, 2)], (2, 6): [(2, 1)], (2, 7): [(2, 1)],
    (2, 8): [(2, 1)], (2, 9): [(2, 5)],
    (3, 1): [(1, 2)], (3, 5): [(3, 2)], (3, 6): [(3, 2), (3, 3)], (3, 7): [(3, 2)], (3, 8): [(3, 2), (3, 3)],
    (3, 9): [(3, 3)], (3, 10): [(3, 9)],
    (4, 1): [(3, 1), (3, 2)], (4, 2): [(4, 1), (3, 3)], (4, 3): [(4, 2), (3, 2), (3, 5)], (4, 4): [(4, 2), (3, 3)],
    (4, 5): [(4, 4), (3, 6)], (4, 6): [(4, 4), (3, 6), (3, 8)], (4, 8): [(4, 4)], (4, 9): [(4, 4)],
    (5, 1): [(1, 2)], (5, 4): [(5, 2)], (5, 5): [(5, 1), (1, 5)], (5, 6): [(1, 5), (5, 2), (5, 5)], (5, 7): [(5, 2), (5, 6)],
    (5, 8): [(5, 2), (5, 3), (5, 7)], (5, 9): [(5, 2), (3, 9)], (5, 10): [(5, 2)],
    (6, 1): [(1, 2), (2, 1)], (6, 4): [(6, 2), (3, 2)], (6, 5): [(6, 2), (6, 4)], (6, 7): [(6, 5)],
    (6, 8): [(6, 5), (6, 6), (5, 3)], (6, 9): [(6, 2), (2, 8)],
    (7, 1): [(1, 2), (5, 5)], (7, 3): [(7, 1)], (7, 4): [(7, 1), (3, 1), (4, 4)], (7, 5): [(7, 1), (3, 3), (3, 7)],
    (7, 6): [(7, 5), (3, 2), (5, 5)], (7, 7): [(7, 5)], (7, 8): [(7, 2), (7, 3), (7, 5), (7, 7)],
    (7, 9): [(7, 5), (7, 7), (3, 9)],
    (8, 1): [(1, 2), (1, 5)], (8, 2): [(8, 1), (3, 3)], (8, 3): [(8, 2), (7, 5)], (8, 4): [(8, 1), (6, 1)],
    (8, 5): [(8, 4), (6, 5)], (8, 6): [(8, 1), (7, 5)], (8, 8): [(8, 4), (7, 6), (6, 2), (6, 3)],
    (8, 9): [(8, 4), (8, 6), (5, 9), (6, 9)], (8, 10): [(8, 3)],
    (9, 1): [(1, 2)], (9, 2): [(9, 1), (2, 3)], (9, 4): [(9, 2)], (9, 5): [(9, 2), (2, 4)], (9, 9): [(9, 4), (9, 7)],
    (9, 10): [(9, 3), (9, 5)],
    (10, 1): [(2, 4)], (10, 2): [(10, 1), (2, 7)], (10, 6): [(10, 5), (9, 7), (9, 8)],
    (10, 8): [(10, 6), (5, 2), (5, 6)], (10, 9): [(10, 7), (2, 8)],
    (11, 1): [(4, 1)], (11, 2): [(11, 1), (5, 1), (5, 2), (5, 3), (5, 7)],
    (11, 3): [(11, 1), (6, 5), (6, 6), (6, 8)], (11, 4): [(11, 1), (11, 2), (11, 3), (3, 2), (4, 1)],
    (11, 5): [(11, 1)], (11, 6): [(11, 1), (11, 2), (11, 3), (11, 4)], (11, 7): [(11, 1), (6, 6)],
    (11, 8): [(11, 7), (5, 2)],
}
LINKS = {(2, 9), (3, 10), (4, 9), (5, 10), (8, 10), (9, 10)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(s == SECTIONS[c] for c, s in LINKS)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    us = SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else [])
    out = set()
    for u in us:
        out |= chapter(u) if isinstance(u, int) else {u}
    return out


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
    "milestone": sections(1, (2, 1, 1), (3, 1, 3), (4, 1, 2), (4, 4, 4), (5, 1, 2), (5, 5, 6), (6, 1, 2), (6, 4, 5),
                          (8, 1, 1), (8, 4, 5)),
    "N11": sections(1, 3, 4, (5, 1, 2), (5, 5, 5), 7, (8, 1, 3)),
    "N22": sections(1, 2, 3, (4, 1, 1), 5, 6, (7, 1, 1), (7, 5, 6), 8, 9, 10, 11),
    "N17 and C18": sections((1, 1, 5), 2, (5, 1, 2), (5, 5, 6), 9, 10),
    "C15 and C23": sections(1, 2, 3, 4, 5, 6, 7),
    "C15 with energy": sections(1, 2, 3, 4, 5, 6, 7, (8, 1, 1), (8, 4, 5)),
    "one semester": sections(1, 2, 3, (4, 1, 4), (5, 1, 6), (6, 1, 6), (7, 1, 5), (8, 1, 6)),
    "one semester with project": sections(1, 2, 3, (4, 1, 4), (5, 1, 6), (6, 1, 6), (7, 1, 5), (8, 1, 6), 9),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the left column, Part II
# the wide middle, Part III the right column and Part IV the top row. The rows are the same in every part, so the
# arrows 1 to 3, 3 to 4, 2 to 6, 5 to 7, 6 to 8 and 9 to 10 run straight across. The arrow from 5 to 10 goes up the gap
# between Parts I and II and crosses the arrow from 2 to 6, the one crossing. The arrow from 4 to 11 goes round the
# right side.
W, H = 4.7, 1.0
XS = [2.75, 9.0, 14.3, 20.55]
YS = [0.8, 3.0, 5.2, 8.6]
AT = {1: (XS[0], YS[0]), 2: (XS[0], YS[2]), 3: (XS[1], YS[0]), 4: (XS[2], YS[0]), 5: (XS[1], YS[1]),
      6: (XS[1], YS[2]), 7: (XS[3], YS[1]), 8: (XS[3], YS[2]), 9: (XS[0], YS[3]), 10: (XS[1], YS[3]),
      11: (XS[3], YS[3])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.1, 5.5, 6.7), "II": (6.25, -0.1, 17.05, 6.7), "III": (17.8, 2.1, 23.3, 6.7),
         "IV": (0.0, 7.7, 23.3, 10.1)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
GAP = (FRAME["I"][2] + FRAME["II"][0]) / 2   # the arrow from 5 to 10 runs between Parts I and II
OVER = (FRAME["II"][3] + FRAME["IV"][1]) / 2   # and turns between Parts II and IV
OUT = FRAME["III"][2] + 0.5                  # the arrow from 4 to 11 runs outside the right side of the figure
ENTER10 = BOX[10][0] + 0.6                   # where the arrow from 5 enters the bottom of 10
UP, DOWN = 0.25, -0.25                       # two arrows leave the right side of 4 and of 6 at these heights
ROUTE = {(5, 10): [(BOX[5][0] - g, AT[5][1]), (GAP, AT[5][1]), (GAP, OVER), (ENTER10, OVER),
                   (ENTER10, BOX[10][1] - g)],
         (4, 7): [(BOX[4][2] + g, AT[4][1] + UP), (AT[7][0], AT[4][1] + UP), (AT[7][0], BOX[7][1] - g)],
         (4, 11): [(BOX[4][2] + g, AT[4][1] + DOWN), (OUT, AT[4][1] + DOWN), (OUT, AT[11][1]),
                   (BOX[11][2] + g, AT[11][1])],
         (6, 8): [(BOX[6][2] + g, AT[6][1] + DOWN), (BOX[8][0] - g, AT[6][1] + DOWN)],
         (6, 11): [(BOX[6][2] + g, AT[6][1] + UP), (AT[4][0], AT[6][1] + UP), (AT[4][0], AT[11][1]),
                   (BOX[11][0] - g, AT[11][1])]}
for a, b in ARROWS:
    if (a, b) in ROUTE:
        continue
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:   # along a row, left to right
        ROUTE[a, b] = [(BOX[a][2] + g, ay), (BOX[b][0] - g, by)]
    else:          # up a column
        assert ax == bx, (a, b)
        ROUTE[a, b] = [(ax, BOX[a][3] + g), (bx, BOX[b][1] - g)]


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
assert CROSSINGS == {((2, 6), (5, 10))}

ALT = ("Eleven small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts. The boxes of Chapters 3, 4, 5, 6 and 8, which hold the proof of the milestone, are "
       "shaded. Part I is the left column, with Chapter 1 at the bottom and Chapter 2 at the top and an arrow up from 1 "
       "to 2. Part II is the wide middle, with Chapters 3, 5 and 6 from bottom to top on its left, arrows up from 3 to "
       "5 and from 5 to 6, and Chapter 4 at the bottom right with an arrow from 3 to 4. Part III is the right column, "
       "with Chapter 7 below Chapter 8 and an arrow up from 7 to 8. Part IV runs along the top, with Chapter 9 above 2, "
       "Chapter 10 above 6 and Chapter 11 above 8. Arrows run straight across to the right from 1 to 3, from 2 to 6, "
       "from 5 to 7, from 6 to 8 and from 9 to 10. An arrow goes up from 2 to 9. An arrow from 4 runs right and up into "
       "7. Another arrow from 4 runs up outside the right side of the figure and into 11 from the right. An arrow from "
       "6 runs right and up and into 11 from the left. An arrow from 5 runs left, up between Parts I and II across the "
       "arrow from 2 to 6, and into 10 from below.")


@figure("n9-front-chapter-graph", size=(FULL, 2.7), alt=ALT)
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
