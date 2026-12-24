"""P8, front matter, fig:p8-chapter-graph. The twelve chapters of P8 in their five parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Tails", 2: "Vectors", 3: "Concentration", 4: "Products", 5: "Entropy", 6: "Nets", 7: "Matrix sums",
          8: "Comparison", 9: "VC classes", 10: "Chaining", 11: "Uses", 12: "Milestone"}
PARTS = {"I": [1, 2], "II": [3, 4, 5], "III": [6, 7], "IV": [8, 9, 10], "V": [11, 12]}
MILESTONE = {1, 3, 6, 8, 10, 12}   # the chapters that lead to the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/69_p8.md, Sections 3 and 4.
USES = {2: [1], 3: [1, 2], 4: [3], 5: [1, 3], 6: [1, 2], 7: [1, 6], 8: [1, 2, 5, 6], 9: [1, 6], 10: [1, 6, 8, 9],
        11: [1, 2, 5, 6, 7, 8], 12: [1, 2, 3, 6, 8, 10]}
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
assert ARROWS == [(1, 2), (2, 3), (2, 6), (3, 4), (3, 5), (5, 8), (6, 7), (6, 8), (6, 9), (7, 11), (8, 10), (8, 11),
                  (9, 10), (10, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it. The last sections 1.10, 3.10, 4.9, 8.10, 9.10 and 11.10 are the Link sections, and no section
# names them.
SECTIONS = {1: 10, 2: 9, 3: 10, 4: 9, 5: 9, 6: 8, 7: 9, 8: 10, 9: 10, 10: 9, 11: 10, 12: 9}
SEC_USES = {
    (1, 4): [(1, 2), (1, 3)], (1, 5): [(1, 2), (1, 3)], (1, 6): [(1, 5), (1, 4)], (1, 8): [(1, 2), (1, 3)],
    (1, 9): [(1, 1), (1, 3)], (1, 10): [(1, 4)],
    (2, 1): [(1, 1)], (2, 2): [(1, 3), (1, 5), (1, 6)], (2, 3): [(2, 1), (2, 2)], (2, 4): [(2, 1), (2, 3)],
    (2, 5): [(2, 3), (2, 4), (1, 3), (1, 4)], (2, 6): [(2, 4)],
    (2, 7): [(2, 1), (2, 6)], (2, 8): [(2, 4)], (2, 9): [(2, 1), (2, 4)],
    (3, 2): [(3, 1), (1, 2), (1, 3)], (3, 3): [(1, 2), (1, 8)], (3, 4): [(3, 3), (2, 4)],
    (3, 5): [(3, 1), (3, 2), (3, 3)], (3, 6): [(3, 2), (3, 3), (3, 5), (2, 9)], (3, 7): [(3, 4), (1, 6)],
    (3, 8): [(3, 3), (3, 4)], (3, 9): [(3, 1), (3, 3), (2, 6)],
    (3, 10): [(3, 7)],
    (4, 1): [(3, 3), (3, 6)], (4, 4): [(4, 2), (4, 3)], (4, 5): [(4, 2), (4, 3)], (4, 7): [(4, 4), (4, 5)],
    (4, 8): [(4, 2), (4, 3)], (4, 9): [(4, 2), (4, 3), (4, 5)],
    (5, 2): [(5, 1), (3, 3)], (5, 3): [(5, 1)], (5, 5): [(5, 2), (5, 3)], (5, 6): [(5, 3), (5, 5), (3, 3)],
    (5, 7): [(5, 1), (5, 3), (5, 6), (1, 7)], (5, 8): [(5, 4), (5, 5), (5, 6)],
    (5, 9): [(5, 1), (5, 2), (5, 5), (5, 6), (5, 7)],
    (6, 1): [(1, 4), (2, 2)], (6, 2): [], (6, 3): [(1, 4), (6, 2)],
    (6, 4): [(1, 3), (1, 5), (1, 6), (2, 3), (2, 5), (6, 1), (6, 2), (6, 3)], (6, 5): [(1, 2), (1, 5), (1, 6), (2, 2)],
    (6, 6): [(6, 3)], (6, 7): [(2, 6), (6, 3), (6, 4), (6, 5)], (6, 8): [(6, 1), (6, 2), (6, 7)],
    (7, 1): [], (7, 3): [(7, 1)], (7, 4): [(7, 1), (7, 2), (7, 3)], (7, 5): [(7, 1), (7, 2), (7, 3), (7, 4)],
    (7, 6): [(7, 1), (7, 2), (7, 4), (7, 5)], (7, 7): [(1, 8), (6, 3), (7, 2), (7, 6)],
    (7, 8): [(1, 7), (7, 6), (7, 7)], (7, 9): [(7, 1), (7, 3), (7, 5), (7, 6), (7, 7)],
    (8, 1): [], (8, 2): [], (8, 3): [(8, 1), (8, 2)], (8, 4): [(8, 1), (8, 2)],
    (8, 5): [(8, 2), (8, 3)],
    (8, 6): [(2, 1), (5, 6), (6, 1), (8, 1), (8, 3), (8, 5)], (8, 7): [(1, 8), (6, 2), (8, 1), (8, 4)],
    (8, 8): [(1, 8), (2, 1), (5, 6), (8, 1), (8, 4), (8, 6)], (8, 9): [(5, 6), (8, 7), (8, 8)], (8, 10): [(8, 1), (8, 4)],
    (9, 1): [], (9, 3): [], (9, 5): [(1, 8), (9, 1), (9, 2), (9, 3), (9, 4)], (9, 6): [(6, 2), (9, 3), (9, 4)],
    (9, 7): [(9, 1), (9, 2)], (9, 8): [(9, 1), (9, 2), (9, 3), (9, 4), (9, 5)],
    (9, 9): [(9, 2), (9, 3), (9, 4), (9, 5)], (9, 10): [(9, 1), (9, 3), (9, 5)],
    (10, 1): [(1, 8)], (10, 2): [(1, 2), (1, 4), (1, 8), (8, 1), (10, 1)], (10, 3): [(6, 2), (10, 2)],
    (10, 4): [(1, 2), (10, 2), (10, 3)], (10, 5): [(1, 8), (10, 2), (10, 3), (10, 4)],
    (10, 6): [(1, 8), (10, 2), (10, 3)], (10, 7): [(9, 1), (9, 2), (9, 6), (10, 2), (10, 3)],
    (10, 8): [(6, 2), (8, 7), (10, 3)], (10, 9): [(6, 2), (10, 3)],
    (11, 1): [(2, 1)], (11, 2): [(1, 3), (1, 5), (1, 6), (6, 2), (6, 3), (8, 6), (11, 1)],
    (11, 3): [(2, 5), (6, 4), (7, 6), (7, 7), (11, 1), (11, 2)], (11, 4): [(6, 6), (11, 2), (11, 3)],
    (11, 5): [(8, 8), (11, 1)], (11, 6): [(2, 5), (6, 4), (11, 1), (11, 5)], (11, 7): [(5, 6), (8, 8)],
    (11, 8): [(5, 2), (8, 6), (11, 5)], (11, 9): [(11, 1), (11, 5)], (11, 10): [(11, 5), (11, 6)],
    (12, 1): [(10, 8)], (12, 2): [(1, 2), (6, 2), (10, 2), (12, 1)], (12, 3): [(1, 8), (3, 3), (8, 1), (8, 7), (12, 2)],
    (12, 4): [(12, 3)], (12, 5): [(8, 1), (12, 2), (12, 3), (12, 4)],
    (12, 6): [(1, 4), (8, 8), (10, 8), (12, 2), (12, 5)],
    (12, 7): [(1, 2), (1, 3), (1, 5), (1, 6), (2, 2), (2, 3), (12, 2), (12, 5)],
    (12, 8): [(12, 1), (12, 2), (12, 5)], (12, 9): [(12, 1), (12, 2), (12, 5)],
}
LINKS = {(1, 10), (3, 10), (4, 9), (8, 10), (9, 10), (11, 10)}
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
PATHS = {
    "milestone": sections((1, 1, 4), (1, 8, 8), (3, 1, 3), (6, 2, 2), (8, 1, 4), (8, 7, 7), (10, 1, 3), (10, 8, 8),
                          (12, 1, 5)),
    "C12": sections(1, (2, 1, 4), (3, 1, 4), (5, 1, 6), (6, 1, 3), (8, 1, 1), 9, (10, 1, 7)),
    "P9": sections(1, 2, 3, (5, 1, 6), 6, 7, (8, 1, 6)),
    "P15": sections(1, 2, 3, (5, 1, 6), 6, 7, 8, 11),
    "C26": sections(1, 2, (3, 1, 7), 6, 7),
    "N46 and G42": sections(1, 2, 3, (5, 1, 6), (6, 1, 4), 8, (10, 1, 4), (10, 8, 8), (12, 1, 7)),
    "one semester": sections(1, 2, 3, (5, 1, 6), (6, 1, 4), (7, 1, 6), (8, 1, 4), (9, 1, 5), (10, 1, 4)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. The boxes stand in five columns and
# four rows. Part II is above Parts I and III, and Parts IV and V are on the right. The arrow from 6 to 8 runs between
# Part II and Part III, and the arrow from 7 to 11 runs below Part IV and up at the right edge.
W, H = 4.4, 1.0
XS = [2.4, 7.5, 12.6, 17.7, 22.8]
YS = [0.8, 3.0, 6.4, 8.6]
AT = {1: (XS[0], YS[0]), 2: (XS[0], YS[1]), 3: (XS[0], YS[2]), 4: (XS[0], YS[3]), 5: (XS[1], YS[2]),
      6: (XS[1], YS[1]), 7: (XS[1], YS[0]), 8: (XS[2], YS[2]), 9: (XS[2], YS[1]), 10: (XS[3], YS[1]),
      11: (XS[4], YS[2]), 12: (XS[4], YS[1])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 0.0, 4.8, 4.4), "II": (0.0, 5.5, 9.9, 10.0), "III": (5.1, 0.0, 9.9, 4.4),
         "IV": (10.2, 2.1, 20.1, 7.8), "V": (20.4, 2.1, 25.2, 7.8)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
GAP, EDGE = 4.95, 25.6   # the height of the arrow from 6 to 8, and the place of the arrow from 7 to 11 on the right
ROUTE = {(6, 8): [(XS[1] + 0.6, BOX[6][3] + g), (XS[1] + 0.6, GAP), (XS[2], GAP), (XS[2], BOX[8][1] - g)],
         (8, 10): [(BOX[8][2] + g, YS[2] - 0.25), (XS[3], YS[2] - 0.25), (XS[3], BOX[10][3] + g)],
         (8, 11): [(BOX[8][2] + g, YS[2] + 0.25), (BOX[11][0] - g, YS[2] + 0.25)],
         (7, 11): [(BOX[7][2] + g, YS[0]), (EDGE, YS[0]), (EDGE, YS[2]), (BOX[11][2] + g, YS[2])]}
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
       "frames for the five parts. The boxes of Chapters 1, 3, 6, 8, 10 and 12, which lead to the milestone, are "
       "shaded. Part I is at the bottom left, with Chapter 2 above Chapter 1 and an arrow up from 1 to 2. Part II is "
       "above it, with Chapter 3 at the left, Chapter 4 above 3 and Chapter 5 to the right of 3, and arrows from 3 "
       "to 4 and from 3 to 5. An arrow goes up from 2 to 3. Part III is to the right of Part I, with Chapter 6 above "
       "Chapter 7 and an arrow down from 6 to 7. An arrow goes right from 2 to 6. Part IV is in the middle right, "
       "with Chapter 8 above Chapter 9 and Chapter 10 to the right of 9. Arrows go from 5 to 8, from 6 to 8, from 6 "
       "to 9, from 8 to 10 and from 9 to 10. Part V is at the right, with Chapter 11 above Chapter 12. Arrows go "
       "from 8 to 11, from 10 to 12, and from 7 along the bottom and up the right side to 11.")


@figure("p8-front-chapter-graph", size=(FULL, 2.75), alt=ALT)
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
