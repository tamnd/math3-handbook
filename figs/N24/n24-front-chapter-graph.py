"""N24, front matter, fig:n24-chapter-graph. The twelve chapters of N24 in their five parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Volterra", 2: "Fredholm", 3: "Singular values", 4: "Abel, Radon", 5: "Potentials", 6: "Cauchy integral",
          7: "Singular kernel", 8: "Jump problems", 9: "Half-line", 10: "Toeplitz", 11: "Index", 12: "Programs"}
PARTS = {"I": [1, 2, 3], "II": [4, 5], "III": [6, 7, 8], "IV": [9, 10, 11], "V": [12]}
MILESTONE = {8, 10, 11}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/82_n24.md, Section 4.
USES = {4: [1, 3], 5: [2], 7: [2, 5, 6], 8: [6], 9: [1, 8], 10: [2], 11: [2, 6, 8, 9, 10], 12: [2, 5, 6, 7]}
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
assert ARROWS == [(1, 4), (1, 9), (2, 5), (2, 10), (3, 4), (5, 7), (6, 7), (6, 8), (7, 12), (8, 9), (9, 11),
                  (10, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use, from the table of
# docs/plan/82_n24.md, Section 4. The last section of each chapter is its Link section, and no section names one.
SECTIONS = {1: 10, 2: 10, 3: 10, 4: 10, 5: 10, 6: 9, 7: 8, 8: 10, 9: 9, 10: 10, 11: 10, 12: 10}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 3)], (1, 5): [(1, 3), (1, 4)], (1, 6): [(1, 3)],
    (1, 7): [(1, 3)], (1, 8): [(1, 7)], (1, 9): [(1, 7), (1, 8)], (1, 10): [],
    (2, 1): [], (2, 2): [], (2, 3): [], (2, 4): [(2, 2)], (2, 5): [(2, 4)], (2, 6): [(2, 2), (2, 4), (2, 5)],
    (2, 7): [(2, 4), (2, 5), (2, 6)], (2, 8): [(2, 4), (2, 5)], (2, 9): [(2, 2), (2, 8)], (2, 10): [],
    (3, 1): [], (3, 2): [], (3, 3): [(3, 2)], (3, 4): [(3, 3)], (3, 5): [(3, 3)], (3, 6): [(3, 2), (3, 3)],
    (3, 7): [(3, 2)], (3, 8): [(3, 7)], (3, 9): [], (3, 10): [],
    (4, 1): [], (4, 2): [(1, 4)], (4, 3): [(3, 3), (4, 2)], (4, 4): [(1, 4), (1, 6), (4, 2)], (4, 5): [(4, 2)],
    (4, 6): [(4, 2)], (4, 7): [(4, 6)], (4, 8): [(4, 4), (4, 6)], (4, 9): [(4, 6)], (4, 10): [],
    (5, 1): [], (5, 2): [], (5, 3): [(2, 3), (5, 2)], (5, 4): [(2, 3), (5, 2), (5, 3)],
    (5, 5): [(2, 3), (5, 2), (5, 3), (5, 4)], (5, 6): [(2, 3), (5, 2), (5, 3), (5, 4), (5, 5)],
    (5, 7): [(5, 2), (5, 4), (5, 6)],
    (5, 8): [(2, 3), (5, 2), (5, 3), (5, 4), (5, 5), (5, 6), (5, 7)],
    (5, 9): [(2, 3), (5, 2), (5, 3), (5, 4), (5, 5), (5, 6), (5, 8)],
    (5, 10): [],
    (6, 1): [], (6, 2): [], (6, 3): [(6, 2)], (6, 4): [(6, 2), (6, 3)], (6, 5): [(6, 2), (6, 3), (6, 4)],
    (6, 6): [(6, 2), (6, 3), (6, 4), (6, 5)], (6, 7): [(6, 5)], (6, 8): [(6, 2), (6, 3), (6, 4), (6, 5)], (6, 9): [],
    (7, 1): [], (7, 2): [(6, 4), (6, 5), (6, 6)], (7, 3): [(2, 3), (6, 2), (6, 3), (6, 6), (7, 2)],
    (7, 4): [(2, 3), (6, 2), (6, 3), (6, 4), (6, 5), (6, 6), (7, 2), (7, 3)], (7, 5): [(6, 3), (6, 4), (7, 2)],
    (7, 6): [(5, 4), (5, 7), (6, 6), (7, 5)], (7, 7): [(6, 8), (7, 5)], (7, 8): [],
    (8, 1): [(6, 4), (6, 5)], (8, 2): [], (8, 3): [(6, 4), (6, 5), (6, 6), (8, 2)], (8, 4): [(6, 4), (8, 3)],
    (8, 5): [(6, 4), (6, 5), (6, 6), (8, 2), (8, 3), (8, 4)], (8, 6): [(6, 4), (6, 5), (6, 8), (8, 2), (8, 3), (8, 4)],
    (8, 7): [(6, 4), (6, 6), (8, 2)], (8, 8): [(8, 2), (8, 3), (8, 4)], (8, 9): [(6, 6)], (8, 10): [],
    (9, 1): [], (9, 2): [(1, 8)], (9, 3): [(1, 8), (8, 2), (9, 2)], (9, 4): [(9, 2), (9, 3)],
    (9, 5): [(9, 2), (9, 3), (9, 4)], (9, 6): [(9, 3)], (9, 7): [(9, 2), (9, 3)], (9, 8): [(9, 3), (9, 4)], (9, 9): [],
    (10, 1): [], (10, 2): [], (10, 3): [(10, 2)], (10, 4): [(10, 3)], (10, 5): [(10, 2)], (10, 6): [(10, 3), (10, 5)],
    (10, 7): [(2, 9)], (10, 8): [(2, 9), (10, 3), (10, 4), (10, 5), (10, 7)],
    (10, 9): [(10, 2), (10, 4), (10, 5), (10, 8)], (10, 10): [],
    (11, 1): [], (11, 2): [], (11, 3): [(10, 3), (10, 4), (11, 2)], (11, 4): [(8, 2), (10, 3), (11, 2), (11, 3)],
    (11, 5): [(10, 2), (10, 3), (11, 4)], (11, 6): [(2, 9), (10, 3), (10, 4), (11, 2), (11, 4)],
    (11, 7): [(6, 5), (6, 6), (8, 2), (10, 3), (11, 2), (11, 4), (11, 5)],
    (11, 8): [(8, 2), (9, 2), (10, 3), (11, 4), (11, 5)],
    (11, 9): [(8, 2), (8, 8), (10, 3), (11, 2), (11, 3), (11, 4)], (11, 10): [],
    (12, 1): [], (12, 2): [], (12, 3): [(12, 2)], (12, 4): [(2, 4), (12, 3)], (12, 5): [(5, 5), (12, 3)],
    (12, 6): [(5, 4), (7, 6), (12, 3), (12, 5)], (12, 7): [(5, 2), (5, 5), (6, 4), (12, 5)], (12, 8): [],
    (12, 9): [(12, 2), (12, 3)], (12, 10): [],
}
# Section 10.4 uses Section 2.9 only for the trace formula of a product, which Sections 10.8 and 11.6 need. A path
# without these two sections can leave Section 2.9 out.
IN_PART = {(10, 4): [(2, 9)]}
assert all((2, 9) in SEC_USES[x] for x in ((10, 8), (11, 6)))
# The sections that name another section only to compare with it. A reading path need not hold the section that it
# names.
NAMED = {(3, 3): [(2, 2)], (3, 6): [(2, 8)], (3, 9): [(2, 3), (2, 5), (2, 6)], (5, 7): [(7, 6)],
         (7, 2): [(6, 7)], (7, 4): [(8, 5), (11, 7)], (7, 6): [(12, 6)], (7, 7): [(7, 6)], (8, 5): [(7, 4)],
         (8, 6): [(7, 5)], (8, 7): [(5, 6), (8, 3)], (8, 9): [(8, 8)],
         (9, 3): [(8, 3)], (9, 4): [(8, 5), (10, 3)], (9, 6): [(7, 7)], (9, 7): [(9, 4)],
         (11, 2): [(7, 3)], (11, 3): [(6, 6), (7, 3)], (11, 5): [(9, 8), (10, 6)], (11, 6): [(8, 2)],
         (11, 7): [(7, 3), (7, 4), (8, 5)], (11, 8): [(9, 4), (9, 5)],
         (11, 9): [(11, 7), (11, 8)], (12, 4): [(1, 3), (3, 5)], (12, 6): [(1, 4), (4, 2)],
         (12, 7): [(6, 6)], (12, 8): [(5, 5), (12, 7)], (12, 9): [(12, 6)]}
LINKS = {(c, n) for c, n in SECTIONS.items()}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert not any(SEC_USES[x] for x in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use the chapters that the chapter uses.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), c


def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((8, 2, 2), (10, 2, 4), (11, 2, 4)),
    "memory": sections((1, 2, 9)),
    "determinants": sections((2, 2, 2), (2, 4, 9), (12, 2, 4)),
    "first kind": sections((1, 2, 4), (1, 6, 6), (3, 2, 8), (4, 2, 9)),
    "Laplace solver": sections((2, 2, 4), (5, 2, 9), (6, 2, 6), (7, 2, 2), (7, 5, 6), (12, 2, 9)),
    "jump problems": sections((2, 3, 3), (6, 2, 8), (7, 2, 5), (7, 7, 7), (8, 2, 9)),
    "half-line": sections((1, 2, 3), (1, 7, 8), (8, 2, 2), (9, 2, 8)),
    "Toeplitz determinants": sections((2, 2, 2), (2, 4, 5), (2, 8, 9), (10, 2, 9)),
    "index": sections((1, 2, 3), (1, 7, 8), (2, 2, 2), (2, 4, 5), (2, 8, 9), (6, 2, 6), (8, 2, 4), (8, 8, 8),
                      (9, 2, 2), (10, 2, 4), (11, 2, 9)),
    "one semester": sections((1, 2, 4), (2, 2, 5), (3, 2, 5), (3, 7, 7), (5, 2, 6), (6, 2, 6), (7, 2, 4), (8, 2, 5),
                             (10, 2, 5), (11, 2, 5), (11, 7, 7), (12, 2, 3), (12, 5, 5)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
    assert not path & LINKS and all(s > 1 for _, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are five columns and three rows.
W, H = 4.4, 1.0
XS = [2.35, 7.5, 12.65, 17.8, 22.95]
YS = [0.8, 2.7, 4.6]
AT = {1: (XS[0], YS[2]), 3: (XS[0], YS[1]), 2: (XS[0], YS[0]), 4: (XS[1], YS[2]), 5: (XS[1], YS[0]),
      8: (XS[2], YS[2]), 6: (XS[2], YS[1]), 7: (XS[2], YS[0]), 12: (XS[3], YS[0]), 9: (XS[4], YS[2]),
      11: (XS[4], YS[1]), 10: (XS[4], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {p: (XS[i] - 2.35, 0.0, XS[i] + 2.35, 2.3 if p == "V" else 6.1)
         for p, i in {"I": 0, "II": 1, "III": 2, "V": 3, "IV": 4}.items()}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
TOP, BOTTOM = 6.55, -0.45   # the heights of the arrows that run above and below all frames
OFF = 1.0                   # the arrow into Chapter 9 passes at the right of the label of its part
ROUTE = {(1, 9): [(AT[1][0] + OFF, BOX[1][3] + g), (AT[1][0] + OFF, TOP), (AT[9][0] + OFF, TOP),
                  (AT[9][0] + OFF, BOX[9][3] + g)],
         (2, 10): [(AT[2][0], BOX[2][1] - g), (AT[2][0], BOTTOM), (AT[10][0], BOTTOM), (AT[10][0], BOX[10][1] - g)],
         (3, 4): [(BOX[3][2] + g, YS[1]), (AT[4][0], YS[1]), (AT[4][0], BOX[4][1] - g)]}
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
       "frames for the five parts. The boxes of Chapters 8, 10 and 11, which have sections on the shortest path to "
       "the milestone, are shaded. The frames stand side by side in the order Part I, II, III, V and IV. Part I is a "
       "column with Chapters 1, 3 and 2 from top to bottom. Part II has Chapter 4 at the top and Chapter 5 at the "
       "bottom. Part III has Chapters 8, 6 and 7 from top to bottom. Part V is a low frame with Chapter 12 at the "
       "bottom. Part IV has Chapters 9, 11 and 10 from top to bottom. Arrows go right in the top row from 1 to 4 and "
       "from 8 to 9, and in the bottom row from 2 to 5, from 5 to 7 and from 7 to 12. An arrow from 3 runs "
       "right and up to 4. From 6 one arrow goes up to 8 and one goes down to 7. From 1 an arrow "
       "runs above all frames to 9, and from 2 one runs below all frames to 10. Arrows go down from 9 to 11 and up "
       "from 10 to 11.")


@figure("n24-front-chapter-graph", size=(FULL, 2.2), alt=ALT)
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
