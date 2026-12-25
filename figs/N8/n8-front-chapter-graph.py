"""N8, front matter, fig:n8-chapter-graph. The twelve chapters of N8 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and exactly one pair of arrows cross. One crossing cannot be avoided,
since the arrows contain a graph K(3,3).
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Fourier series", 2: "Convergence", 3: "The $L^2$ theory", 4: "Series at work",
          5: "Fourier transform", 6: "Plancherel", 7: "Poisson summation", 8: "Distributions",
          9: "Finite groups", 10: "Pontryagin duality", 11: "Uncertainty", 12: "Equations"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6, 7, 8], "III": [9, 10], "IV": [11, 12]}
CORE = {1, 2, 3, 5, 6}
# The chapters that each chapter uses, from the prerequisites and the references of the written chapters. A chapter
# that only compares or recalls a result of another chapter does not use it.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2], 6: [1, 5], 7: [1, 2, 3, 4, 5, 6], 8: [1, 3, 5, 6, 7], 9: [1],
        10: [1, 3, 5, 6, 9], 11: [5, 6, 7, 9], 12: [4, 5, 6, 8]}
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
assert ARROWS == [(1, 2), (1, 9), (2, 3), (2, 5), (3, 4), (3, 10), (4, 7), (5, 6), (6, 7), (6, 10), (7, 8),
                  (7, 11), (8, 12), (9, 10), (9, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A whole number in a list stands for a whole
# chapter. A section that the list does not name uses the section before it, and the first section of a chapter
# uses the chapters that the chapter uses. The last sections 2.9, 4.8, 5.8, 7.7, 9.8, 10.8 and 12.7 are the Link
# sections, and no section names them.
SECTIONS = {1: 7, 2: 9, 3: 7, 4: 8, 5: 8, 6: 7, 7: 7, 8: 8, 9: 8, 10: 8, 11: 7, 12: 7}
SEC_USES = {
    (2, 1): [1], (2, 2): [(2, 1), (1, 6)], (2, 4): [(1, 6), (2, 3)], (2, 5): [(2, 2), (2, 4)],
    (2, 6): [(2, 4), (2, 5), (1, 3)], (2, 7): [(2, 2), (2, 5)], (2, 8): [(2, 2), (2, 3)], (2, 9): [(2, 3), (2, 5)],
    (3, 1): [1], (3, 2): [(3, 1), (2, 5)], (3, 4): [(3, 3), (1, 4), (2, 6)], (3, 6): [(3, 2), (2, 5)], (3, 7): [(3, 3)],
    (4, 1): [1], (4, 2): [3, (1, 4)], (4, 4): [(1, 3), (2, 5)], (4, 5): [(4, 1), (1, 4), 3], (4, 6): [(4, 5), (2, 4)],
    (4, 7): [(2, 5)], (4, 8): [(4, 4)],
    (5, 1): [1], (5, 2): [(5, 1), (1, 5)], (5, 3): [(5, 2), (1, 4)], (5, 6): [(5, 5), (2, 4)], (5, 8): [(5, 6), (5, 7)],
    (6, 1): [5], (6, 6): [(6, 5), (1, 3)],
    (7, 1): [5], (7, 2): [(7, 1), 1, (2, 6), (4, 6)], (7, 3): [(7, 2), (5, 5)], (7, 6): [(7, 3), 3, 6],
    (7, 7): [(7, 2), (7, 6)],
    (8, 1): [6], (8, 2): [(8, 1), (5, 5)], (8, 4): [(8, 3), (5, 6), (6, 3)], (8, 6): [(8, 5), (7, 3), 1],
    (8, 7): [(8, 5), (3, 4)], (8, 8): [(8, 5)],
    (9, 1): [1], (9, 4): [(9, 3)], (9, 5): [(9, 3)], (9, 6): [(9, 3)], (9, 8): [(9, 3)],
    (10, 1): [1, 5, (9, 3)], (10, 4): [(10, 3), (1, 5), (5, 2)], (10, 5): [(10, 4), (3, 6)],
    (10, 6): [(10, 5), 3, 6, (9, 3)], (10, 7): [(10, 4), (9, 3)], (10, 8): [(10, 5)],
    (11, 1): [5], (11, 2): [(11, 1), 5, 6], (11, 3): [(11, 2), (6, 4)], (11, 4): [(11, 1), 5],
    (11, 5): [(11, 1), 6, (7, 6)], (11, 6): [(9, 3)], (11, 7): [(11, 2), 5, 6],
    (12, 1): [5], (12, 2): [(12, 1), (5, 6), (8, 5), (4, 5)], (12, 3): [(12, 2), 6], (12, 4): [(12, 2), (5, 7), (6, 6)],
    (12, 5): [(12, 1), (8, 7), (8, 8)], (12, 6): [(12, 3), 6, (8, 7)], (12, 7): [(12, 3), (4, 5)],
}
LINKS = {(2, 9), (4, 8), (5, 8), (7, 7), (9, 8), (10, 8), (12, 7)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all((c, s + 1) in SEC_USES for c, s in LINKS if s < SECTIONS[c])


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    us = SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else USES.get(c, []))
    out = set()
    for u in us:
        out |= chapter(u) if isinstance(u, int) else {u}
    return out


# The sections of a chapter use exactly the chapters that the chapter uses.
assert all({u for s in range(1, SECTIONS[c] + 1) for u, _ in sec_uses(c, s)} - {c} == set(USES.get(c, []))
           for c in SECTIONS)


def sections(*parts):
    """The sections named by whole chapters and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        out |= chapter(p) if isinstance(p, int) else {(p[0], s) for s in range(p[1], p[2] + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
CORE_SECTIONS = sections(1, 2, 3, 5, 6)
PATHS = {
    "core": CORE_SECTIONS,
    "N9 and N11": CORE_SECTIONS | sections((4, 1, 1), (4, 5, 6), (7, 1, 3), 8, 12),
    "N12 and N13": CORE_SECTIONS | sections((4, 1, 1), (4, 5, 6), (7, 1, 3), (7, 6, 6), 8, (9, 1, 3), 10, 11),
    "C6": CORE_SECTIONS | sections((4, 1, 1), (4, 5, 6), (7, 1, 3), (7, 6, 6), 9, (11, 1, 2), (11, 7, 7)),
    "D8": sections(1, (2, 1, 6), 3, (4, 4, 4), 9, (11, 6, 6)),
    "one semester": sections(1, 2, 3, (4, 1, 6), 5, 6, (7, 1, 4), (8, 1, 5)),
    "one semester with project": sections(1, 2, 3, (4, 1, 6), 5, 6, (7, 1, 4), (8, 1, 5), 9),
}
assert all(set().union(*(sec_uses(*x) for x in p)) <= p for p in PATHS.values())

# The layout, in the units of the canvas: (x, y) is the centre of a chapter box. Part I is the left column, Part II
# the middle column one row higher, Part III the right column and Part IV the top row. So the arrows from 2 to 5,
# from 4 to 7, from 1 to 9 and from 6 to 10 run straight across. The arrow from 3 to 10 runs in the gap between 5 and
# 6 and crosses the arrow from 5 to 6, the one crossing. The arrow from 9 to 11 goes round the right side.
W, H = 5.8, 1.0
X0, X1, X2 = 3.35, 10.55, 17.75
AT = {1: (X0, 0.8), 2: (X0, 2.6), 3: (X0, 4.4), 4: (X0, 6.2), 5: (X1, 2.6), 6: (X1, 4.4), 7: (X1, 6.2),
      8: (X1, 8.0), 9: (X2, 0.8), 10: (X2, 4.4), 11: (X2, 10.9), 12: (X1, 10.9)}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.1, 6.7, 7.7), "II": (7.2, 1.7, 13.9, 9.5), "III": (14.4, -0.1, 21.1, 5.9),
         "IV": (0.0, 10.0, 21.1, 12.4)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
CHANNEL = (AT[5][1] + AT[6][1]) / 2   # the arrow from 3 to 10 runs between 5 and 6
OUT = FRAME["III"][2] + 0.5           # the arrow from 9 to 11 runs outside the right side of the figure
LEAVE3 = BOX[3][2] - 0.6              # where the arrow from 3 leaves the bottom of 3
ENTER10 = BOX[10][0] + 0.6            # and where it enters the bottom of 10
ROUTE = {(3, 10): [(LEAVE3, BOX[3][1] - g), (LEAVE3, CHANNEL), (ENTER10, CHANNEL), (ENTER10, BOX[10][1] - g)],
         (7, 11): [(BOX[7][2] + g, AT[7][1]), (AT[11][0], AT[7][1]), (AT[11][0], BOX[11][1] - g)],
         (9, 11): [(BOX[9][2] + g, AT[9][1]), (OUT, AT[9][1]), (OUT, AT[11][1]), (BOX[11][2] + g, AT[11][1])]}
for a, b in ARROWS:
    if (a, b) in ROUTE:
        continue
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:   # along a row, left to right
        ROUTE[a, b] = [(BOX[a][2] + g, ay), (BOX[b][0] - g, by)]
    else:          # up a column
        assert ax == bx, (a, b)
        ROUTE[a, b] = [(ax, BOX[a][3] + g), (bx, BOX[b][1] - g)]
assert AT[6][1] - H / 2 > CHANNEL > AT[5][1] + H / 2 and FRAME["III"][3] < AT[7][1]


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
assert CROSSINGS == {((3, 10), (5, 6))}

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in four labelled "
       "frames for the four parts. The boxes of Chapters 1, 2, 3, 5 and 6, the core, are shaded. Part I is the left "
       "column, with Chapters 1, 2, 3 and 4 from bottom to top and arrows up from 1 to 2, from 2 to 3 and from 3 to 4. "
       "Part II is the middle column, one row higher, with Chapters 5, 6, 7 and 8 from bottom to top and arrows up "
       "from 5 to 6, from 6 to 7 and from 7 to 8. Part III is the right column, with Chapter 9 at the bottom and "
       "Chapter 10 two rows higher, and an arrow up from 9 to 10. Part IV runs along the top, with Chapter 12 above "
       "8 and Chapter 11 above 10. Arrows run straight across to the right from 2 to 5, from 4 to 7, from 6 to 10, "
       "and from 1 to 9 under Part II. An arrow goes up from 8 to 12. An arrow from 3 runs right between 5 and 6, "
       "across the arrow from 5 to 6, and up into 10. An arrow from 7 runs right above Part III and up into 11. An "
       "arrow from 9 runs up outside the right side of the figure and into 11 from the right.")


@figure("n8-front-chapter-graph", size=(FULL, 3.2), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.35), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        core = n in CORE
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else "white")
        c.text(AT[n], f"{n} {TITLES[n]}")
    for a, b in ARROWS:
        pts = ROUTE[a, b]
        if len(pts) == 2:
            c.arrow(*pts, width=0.6)
        else:
            c.polyline(pts, width=0.6, arrow="->")
