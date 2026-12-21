"""G6, front matter, fig:g6-chapter-graph. The ten chapters of G6 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Riemann surfaces", 2: "Branched coverings", 3: "Differential forms", 4: "Hodge decomposition",
          5: "Divisors", 6: "Riemann-Roch", 7: "Abel-Jacobi", 8: "Algebraic curves", 9: "Uniformization",
          10: "Fuchsian groups"}
PARTS = {"I": [1, 2], "II": [3, 4, 5, 6], "III": [7, 8], "IV": [9, 10]}
CORE = {1, 2, 3, 4, 5, 6}
# The chapters that each chapter uses, from the section plans of docs/plan/50_g6.md, Section 3.
USES = {2: [1], 3: [1, 2], 4: [1, 3], 5: [1, 2, 3], 6: [1, 2, 3, 4, 5], 7: [1, 3, 4, 5, 6], 8: [1, 2, 3, 5, 6, 7],
        9: [1, 2, 4, 6], 10: [1, 2, 6, 9]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 5), (4, 6), (5, 6), (6, 7), (6, 9), (7, 8), (9, 10)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A whole number in a list stands for a whole
# chapter. A section that the list does not name uses the section before it, and the first section of a chapter
# uses the chapters that the chapter uses. The sections 1.9, 2.8, 4.8, 5.7, 6.7, 7.8, 8.8, 8.9, 9.8, 10.8 and 10.9
# are the Link sections, and no section names them. Chapter 3 has no Link section.
SECTIONS = {1: 9, 2: 8, 3: 7, 4: 8, 5: 7, 6: 7, 7: 8, 8: 9, 9: 8, 10: 9}
SEC_USES = {
    (8, 1): [(1, 7), (5, 6)], (8, 2): [(8, 1), 6], (8, 3): [(8, 2), (5, 6), 6], (8, 5): [(8, 4), (2, 5)],
    (8, 6): [(8, 5), 6, (3, 3)], (8, 7): [(8, 6), 7], (8, 8): [(8, 2), (8, 5)], (8, 9): [(8, 7)],
    (9, 1): [1], (9, 5): [(9, 4), (4, 6), (6, 5)], (9, 6): [(9, 5), (2, 4)], (9, 8): [(9, 7)],
    (10, 1): [(9, 7), (1, 7)], (10, 5): [(10, 4), (2, 7)], (10, 6): [(10, 5), (2, 4), (2, 7)],
    (10, 7): [(10, 6), (6, 5)], (10, 8): [(10, 6)], (10, 9): [(10, 4)],
}
LINKS = {(1, 9), (2, 8), (4, 8), (5, 7), (6, 7), (7, 8), (8, 8), (8, 9), (9, 8), (10, 8), (10, 9)}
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
CORE_SECTIONS = sections(1, 2, 3, 4, 5, 6)
PATHS = {
    "core": CORE_SECTIONS,
    "milestone": CORE_SECTIONS | sections(7, 8),
    "milestone, curves only": CORE_SECTIONS | sections((8, 1, 6)),
    "G15": sections(1, 2, 3, 4, 5, 6, 7, 8),
    "G31": sections(1, 2, 3, 4, 5, (6, 1, 5), 9, 10),
    "T7": CORE_SECTIONS | sections(9, 10),
    "one semester": CORE_SECTIONS | sections((8, 1, 4)),
    "one semester with project": CORE_SECTIONS | sections((8, 1, 4), 9),
}
assert all(set().union(*(sec_uses(*x) for x in p)) <= p for p in PATHS.values())

# The layout, in the units of the canvas: (x, y) is the centre of a chapter box. The chapters climb in a staircase
# from the lower left to the upper middle. Part I is the bottom of the left column. Part II is a square of four boxes
# above it, with Chapters 3 and 4 in the left column and Chapters 5 and 6 in the middle column. Part III stands in
# the middle column above Part II, and Part IV in the right column, with Chapter 9 in the row of Chapter 6. So every
# arrow runs straight up a column or straight across a row.
W, H = 5.8, 1.0
X0, X1, X2 = 3.35, 10.55, 17.75
AT = {1: (X0, 0.8), 2: (X0, 2.6), 3: (X0, 5.5), 4: (X0, 7.3), 5: (X1, 5.5), 6: (X1, 7.3), 7: (X1, 10.2),
      8: (X1, 12.0), 9: (X2, 7.3), 10: (X2, 9.1)}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
# Each part frame holds the boxes of its chapters, with room above them for the name of the part.
FRAME = {p: (min(BOX[n][0] for n in chs) - 0.45, min(BOX[n][1] for n in chs) - 0.4,
             max(BOX[n][2] for n in chs) + 0.45, max(BOX[n][3] for n in chs) + 1.0) for p, chs in PARTS.items()}
for p in FRAME:   # no two frames overlap
    for r in FRAME:
        if p < r:
            f, h = FRAME[p], FRAME[r]
            assert f[2] < h[0] or h[2] < f[0] or f[3] < h[1] or h[3] < f[1], (p, r)
for p, chs in PARTS.items():   # no frame holds the box of a chapter of another part
    f = FRAME[p]
    assert not any(f[0] < BOX[n][2] and BOX[n][0] < f[2] and f[1] < BOX[n][3] and BOX[n][1] < f[3]
                   for n in BOX if n not in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
ROUTE = {}
for a, b in ARROWS:
    (ax, ay), (bx, by) = AT[a], AT[b]
    if ay == by:   # along a row, left to right
        assert ax < bx, (a, b)
        ROUTE[a, b] = [(BOX[a][2] + g, ay), (BOX[b][0] - g, by)]
    else:          # up a column
        assert ax == bx and ay < by, (a, b)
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
assert CROSSINGS == set()

ALT = ("Ten small boxes, one for each chapter of the book, with its number and a short title, in four labelled "
       "frames for the four parts. The boxes of Chapters 1 to 6, the core, are shaded. Part I is at the bottom of "
       "the left column, with Chapter 1 below Chapter 2 and an arrow up from 1 to 2. Part II is a square of four "
       "boxes above Part I: Chapters 3 and 4 in the left column, and Chapters 5 and 6 to their right in the middle "
       "column. An arrow goes up from 2 to 3. Arrows go up from 3 to 4 and from 5 to 6, and across to the right from "
       "3 to 5 and from 4 to 6. Part III is in the middle column above Part II, with Chapter 7 below Chapter 8, an "
       "arrow up from 6 to 7 and an arrow up from 7 to 8. Part IV is in the right column, with Chapter 9 in the row "
       "of Chapter 6 and Chapter 10 above it. An arrow goes across to the right from 6 to 9, and an arrow up from 9 "
       "to 10. No two arrows cross.")


@figure("g6-front-chapter-graph", size=(FULL, 3.5), alt=ALT)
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
        c.arrow(*ROUTE[a, b], width=0.6)
