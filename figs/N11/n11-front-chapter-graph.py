"""N11, front matter, fig:n11-chapter-graph. The twelve chapters of N11 in their five parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Sobolev spaces", 2: "Embeddings", 3: "Weak solutions", 4: "Regularity", 5: "Maximum", 6: "Schauder",
          7: "$L^p$ estimates", 8: "Eigenvalues", 9: "De Giorgi", 10: "Krylov-Safonov", 11: "Quasilinear",
          12: "Systems"}
PARTS = {"I": [1, 2], "II": [3, 4], "III": [5, 6, 7, 8], "IV": [9, 10], "V": [11, 12]}
MILESTONE = {1, 2, 3, 4, 9}   # the chapters that hold the proof of the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/59_n11.md, Sections 3 and 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3], 6: [2, 3, 4, 5], 7: [1, 2, 3, 4, 6], 8: [1, 2, 3, 4, 5, 6, 7],
        9: [1, 2, 3, 4, 5, 6, 7], 10: [2, 5, 6, 7], 11: [4, 5, 6, 9], 12: [1, 2, 3, 4, 6, 7]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 5), (4, 6), (5, 6), (6, 7), (7, 8), (7, 9), (7, 10), (7, 12), (9, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows
assert {a for a, b in FULL_REACH if b == 9} == set(range(1, 8))   # as the caption says

# The sections of each chapter, and the sections that a section uses. A whole number in a list stands for a whole
# chapter. A section that the list does not name uses the section before it. Section 2.10 is a Link section, and no
# section names it. A use is a step of a proof or a definition. A remark that names a section is not a use.
SECTIONS = {1: 9, 2: 10, 3: 9, 4: 8, 5: 9, 6: 9, 7: 9, 8: 9, 9: 9, 10: 8, 11: 9, 12: 9}
SEC_USES = {
    (1, 6): [(1, 3), (1, 4), (1, 5)], (1, 8): [(1, 3), (1, 5)], (1, 9): [(1, 3), (1, 7)],
    (2, 1): [(1, 3)], (2, 2): [(2, 1), (1, 4), (1, 5)], (2, 3): [(2, 1), (1, 4)],
    (2, 4): [(2, 2), (2, 3), (1, 6)], (2, 6): [(2, 4), (2, 5), (1, 5)], (2, 7): [(2, 3)], (2, 8): [(2, 2)],
    (2, 9): [(2, 6), (2, 8)], (2, 10): [(2, 8)],
    (3, 2): [(3, 1), (1, 3), (1, 6)], (3, 3): [(3, 2), (1, 7)], (3, 4): [(3, 2), (3, 3), (1, 8)],
    (3, 5): [(3, 4), (2, 5)], (3, 6): [(3, 4), (3, 5), (1, 7), (2, 5), (2, 6)], (3, 7): [(3, 1), (3, 4)], (3, 8): [(3, 4), (3, 7)],
    (3, 9): [(3, 4), (2, 4), (2, 6)],
    (4, 1): [(3, 2)], (4, 2): [(4, 1), (1, 4)], (4, 3): [(3, 2), (1, 5)], (4, 4): [(4, 2), (4, 3), (2, 4)],
    (4, 5): [(4, 4), (1, 5), (1, 7), (3, 4), (3, 5)],
    (4, 6): [(4, 5), (3, 4), (3, 6), (2, 4), (1, 8)], (4, 7): [(4, 6), (1, 3)],
    (4, 8): [(4, 7), (3, 9)],
    (5, 4): [(5, 2), (5, 3), (1, 5), (1, 8), (2, 2)], (5, 5): [(5, 4), (1, 5), (2, 2), (3, 2), (3, 5)],
    (5, 6): [(5, 2)], (5, 7): [(5, 3), (5, 4)],
    (5, 8): [(5, 3), (5, 5), (3, 4)], (5, 9): [(5, 2), (5, 8)],
    (6, 4): [(6, 3), (2, 6), (3, 4), (4, 3), (4, 4)], (6, 5): [(6, 2), (6, 3), (6, 4), (3, 2)],
    (6, 6): [(6, 5), (4, 5), (5, 2)], (6, 7): [(6, 6), (4, 6)], (6, 8): [(6, 5), (6, 7), (4, 2), (5, 8)],
    (6, 9): [(6, 1), (6, 3), (6, 5), (6, 7)],
    (7, 1): [(4, 1), (6, 1)], (7, 4): [(7, 3), (1, 7), (6, 6)], (7, 5): [(7, 4), (2, 5), (4, 5), (6, 5), (6, 6)],
    (7, 6): [(7, 5), (1, 7), (2, 5), (4, 6)],
    (7, 7): [(7, 2), (7, 3)], (7, 8): [(7, 2), (2, 3), (2, 6), (3, 2), (4, 3)], (7, 9): [(7, 4)],
    (8, 1): [(3, 2)], (8, 2): [(8, 1), (2, 5), (3, 4), (4, 5)], (8, 3): [(8, 2), (2, 6), (3, 6)],
    (8, 4): [(5, 3), (5, 4), (6, 2), (6, 7)], (8, 5): [(8, 2), (1, 5)], (8, 6): [(8, 2), (4, 5)],
    (8, 7): [(2, 4), (2, 5), (3, 2), (5, 3), (6, 8), (7, 6), (1, 6)], (8, 8): [(8, 2), (4, 3), (5, 6), (6, 5), (6, 8)],
    (8, 9): [(8, 4), (8, 5), (5, 9)],
    (9, 1): [(3, 2)], (9, 2): [(9, 1), (5, 4), (4, 3), (3, 3), (2, 2), (1, 5)], (9, 3): [(9, 2), (2, 6), (1, 5)],
    (9, 4): [(9, 3), (7, 7), (2, 2)], (9, 5): [(9, 3), (1, 8)], (9, 6): [(9, 3), (4, 2), (4, 4), (6, 5), (6, 8)],
    (9, 7): [(9, 4), (9, 5)], (9, 8): [(9, 1), (9, 5), (2, 5), (2, 6), (3, 4), (3, 7)], (9, 9): [(9, 3), (9, 8)],
    (10, 1): [(5, 2), (7, 5)], (10, 2): [(10, 1), (5, 2), (2, 2)], (10, 3): [(10, 2), (6, 7), (7, 5), (7, 6)],
    (10, 4): [(10, 2)], (10, 5): [(10, 4), (7, 2)], (10, 7): [(10, 6), (6, 2)], (10, 8): [(10, 2), (5, 9)],
    (11, 2): [(11, 1), (5, 2), (5, 3)], (11, 3): [(11, 1), (11, 2), (6, 2), (6, 7), (6, 8)],
    (11, 4): [(11, 2), (5, 2)], (11, 5): [(11, 2), (11, 4)],
    (11, 6): [(11, 3), (11, 5), (4, 5), (6, 3), (9, 2), (9, 3), (9, 5)],
    (11, 7): [(11, 3), (11, 4), (11, 5), (11, 6), (6, 8)],
    (11, 8): [(11, 2), (11, 7)], (11, 9): [(11, 7), (11, 8)],
    (12, 1): [(3, 2), (3, 3)], (12, 2): [(12, 1), (3, 4), (3, 5)], (12, 3): [(12, 2), (3, 4)],
    (12, 4): [(12, 2), (4, 4), (6, 4), (6, 5)],
    (12, 5): [(12, 1), (12, 4), (1, 3), (3, 7), (6, 3)], (12, 6): [(12, 4), (12, 5)],
    (12, 7): [(12, 4), (2, 6), (4, 3), (6, 3), (6, 4), (7, 8)], (12, 8): [(12, 7), (2, 3), (7, 8)],
    (12, 9): [(12, 3), (12, 5), (12, 6), (12, 7)],
}
LINKS = {(2, 10)}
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


# The reading paths of the front matter contain every section that their sections use. The milestone takes one
# statement from Section 3.3, prop:ewk-dual, and one from Section 5.4, lem:emx-volume. The front matter names both, and
# their proofs use nothing outside the path.
LEMMA = {"milestone": {(3, 3), (5, 4)}}
PATHS = {
    "milestone": sections((1, 1, 6), (2, 1, 6), (3, 1, 2), (4, 3, 3), (9, 1, 3)),
    "N17": sections(1, 2, 3, 4, 5, 6, (7, 1, 3), (7, 7, 8), 9, 11, 12),
    "N22": sections(1, 2, 3, 4, 5, (6, 1, 7), (7, 1, 6), (8, 1, 4)),
    "C10": sections(1, 2, 3, 4, (5, 1, 5), (5, 8, 9)),
    "C18 and G15": sections(1, 2, 3, 4, 5, 6, (7, 1, 3), (7, 7, 7), (8, 1, 6), (9, 1, 6), 11, (12, 1, 3)),
    "one semester": sections(1, 2, 3, (4, 1, 6), (5, 1, 5), (6, 1, 7), (9, 1, 3)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert missing == LEMMA.get(name, set()), (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Parts I, II and III stand side by side
# in two rows, and Parts V and IV are the top row. The path of the arrows starts at Chapter 1 on the left, goes down to 2
# and then to the right. The arrows from 7 to 9 and to 12 leave the top of 7 beside the arrow to 10. They run to the left
# at two heights between the rows, and the arrow to 12 runs below the arrow to 9, so they do not cross.
W, H = 4.6, 1.0
XS = [2.75, 8.9, 15.0, 20.8]
YS = [0.8, 3.0, 6.9]
AT = {1: (XS[0], YS[1]), 2: (XS[0], YS[0]), 3: (XS[1], YS[0]), 4: (XS[1], YS[1]), 5: (XS[2], YS[0]),
      6: (XS[2], YS[1]), 7: (XS[3], YS[1]), 8: (XS[3], YS[0]), 9: (XS[2], YS[2]), 10: (XS[3], YS[2]),
      11: (XS[1], YS[2]), 12: (XS[0], YS[2])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.1, 5.5, 4.5), "II": (6.15, -0.1, 11.65, 4.5), "III": (12.3, -0.1, 23.5, 4.5),
         "V": (0.0, 6.0, 11.65, 8.4), "IV": (12.3, 6.0, 23.5, 8.4)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LOW, HIGH = 5.0, 5.5   # the heights at which the arrows from 7 to 12 and from 7 to 9 run to the left
ROUTE = {(7, 12): [(AT[7][0] - 1.4, BOX[7][3] + g), (AT[7][0] - 1.4, LOW), (AT[12][0], LOW),
                   (AT[12][0], BOX[12][1] - g)],
         (7, 9): [(AT[7][0] - 0.7, BOX[7][3] + g), (AT[7][0] - 0.7, HIGH), (AT[9][0], HIGH),
                  (AT[9][0], BOX[9][1] - g)]}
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
       "for the five parts. The boxes of Chapters 1, 2, 3, 4 and 9, which hold the proof of the milestone, are shaded. "
       "Parts I, II and III stand side by side in two rows. Part I has Chapter 1 above Chapter 2, with an arrow down "
       "from 1 to 2. Part II has Chapter 3 at the bottom and Chapter 4 above it, with an arrow up from 3 to 4. Part III "
       "is a square of four boxes with Chapter 5 at the bottom left, 6 above it, 7 at the top right and 8 below 7. "
       "Arrows run up from 5 to 6, right from 6 to 7 and down from 7 to 8. Along the bottom row, arrows run to the right "
       "from 2 to 3 and from 3 to 5, and in the row above an arrow runs from 4 to 6. In the top row are Part V on the "
       "left, with Chapter 12 and then Chapter 11, and Part IV on the right, with Chapter 9 and then Chapter 10. Three "
       "arrows leave the top of 7: one goes straight up to 10, one goes up and left to 9, and one goes up and far left "
       "to 12. An arrow runs to the left from 9 to 11.")


@figure("n11-front-chapter-graph", size=(FULL, 2.3), alt=ALT)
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
