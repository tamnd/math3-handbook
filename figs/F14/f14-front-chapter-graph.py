"""F14, front matter, fig:f14-chapter-graph. The twelve chapters of F14 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Monoidal", 2: "Coherence", 3: "Pictures", 4: "Hopf algebras", 5: "Braids", 6: "Duals", 7: "Enrichment",
          8: "Coends", 9: "Modules", 10: "Finite groups", 11: "Tannaka", 12: "Deligne"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8], "IV": [9, 10, 11, 12]}
MILESTONE = {10, 11}   # the chapters that prove the milestone
# The chapters that each chapter uses, from docs/plan/80_f14.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 4], 6: [1, 2, 3, 5], 7: [1], 8: [1], 9: [1, 4, 5, 6],
        10: [1, 4, 6, 9], 11: [1, 4, 6, 8, 9], 12: [5, 6, 8, 9, 11]}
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
assert ARROWS == [(1, 2), (1, 7), (1, 8), (2, 3), (3, 4), (4, 5), (5, 6), (6, 9), (8, 11), (9, 10), (9, 11), (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use. Chapters 9 and 10
# end with a Link section, and no section names one.
SECTIONS = {1: 7, 2: 8, 3: 8, 4: 8, 5: 8, 6: 7, 7: 8, 8: 8, 9: 8, 10: 7, 11: 8, 12: 8}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 2), (1, 3)], (1, 5): [(1, 2)], (1, 6): [(1, 5)],
    (1, 7): [(1, 2), (1, 5)],
    (2, 1): [], (2, 2): [(1, 2), (1, 5)], (2, 3): [(1, 2), (1, 5)], (2, 4): [(1, 3), (1, 6), (2, 3)],
    (2, 5): [(2, 2), (2, 4)], (2, 6): [(1, 7), (2, 5)], (2, 7): [(1, 5), (2, 5)], (2, 8): [(2, 5)],
    (3, 1): [], (3, 2): [(1, 2)], (3, 3): [(1, 5), (3, 2)], (3, 4): [(2, 5), (3, 3)], (3, 5): [(3, 4)],
    (3, 6): [(1, 4), (3, 4)], (3, 7): [(3, 3)], (3, 8): [(3, 4)],
    (4, 1): [], (4, 2): [(1, 5), (2, 5), (3, 4)], (4, 3): [(4, 2)], (4, 4): [(4, 3)],
    (4, 5): [(4, 4)], (4, 6): [(3, 4), (4, 5)], (4, 7): [(4, 5)], (4, 8): [(4, 2), (4, 5)],
    (5, 1): [], (5, 2): [(1, 4), (1, 5), (1, 7)], (5, 3): [], (5, 4): [(5, 3)],
    (5, 5): [(2, 4), (2, 5), (5, 2), (5, 3), (5, 4)], (5, 6): [(4, 2), (5, 2)], (5, 7): [(4, 3), (5, 6)],
    (5, 8): [(1, 5), (5, 2)],
    (6, 1): [], (6, 2): [(1, 5), (2, 5), (3, 4)], (6, 3): [(1, 2), (1, 5), (6, 2)], (6, 4): [(1, 2), (6, 2), (6, 3)],
    (6, 5): [(5, 2), (6, 2)], (6, 6): [(1, 2), (1, 4), (5, 2), (5, 5), (6, 2), (6, 5)],
    (6, 7): [(3, 3), (5, 3), (6, 2), (6, 6)],
    (7, 1): [], (7, 2): [(1, 5)], (7, 3): [(7, 2)], (7, 4): [(1, 5), (7, 2)], (7, 5): [(7, 2)],
    (7, 6): [(7, 3), (7, 5)], (7, 7): [(7, 3), (7, 6)], (7, 8): [(7, 3), (7, 6)],
    (8, 1): [], (8, 2): [], (8, 3): [(8, 2)], (8, 4): [(8, 3)], (8, 5): [(8, 4)], (8, 6): [(8, 5)],
    (8, 7): [(1, 5), (8, 3)], (8, 8): [(8, 7)],
    (9, 1): [], (9, 2): [(4, 4), (4, 5), (6, 2)], (9, 3): [(4, 3), (4, 5), (6, 2)], (9, 4): [(1, 2)],
    (9, 5): [(1, 6), (5, 2), (6, 2), (9, 4)], (9, 6): [(4, 5), (4, 8), (9, 2), (9, 3)], (9, 7): [(5, 2), (5, 3), (5, 6), (9, 2)],
    (9, 8): [(4, 5)],
    (10, 1): [], (10, 2): [(1, 5), (4, 4)], (10, 3): [(1, 5), (4, 2), (4, 3), (6, 3), (10, 2)], (10, 4): [(10, 3)],
    (10, 5): [(1, 5), (1, 6), (4, 3), (4, 4), (4, 5), (4, 8), (6, 2), (6, 3), (6, 4), (9, 2), (10, 2), (10, 3)],
    (10, 6): [(1, 5), (6, 4), (10, 3), (10, 5)], (10, 7): [(10, 3)],
    (11, 1): [], (11, 2): [(4, 3), (4, 5)], (11, 3): [(4, 5), (9, 3), (11, 2)],
    (11, 4): [(4, 3), (6, 4), (9, 3)],
    (11, 5): [(1, 5), (1, 6), (6, 3), (6, 4), (8, 2), (11, 2), (11, 3), (11, 4)],
    (11, 6): [(9, 3), (11, 2), (11, 3), (11, 4), (11, 5)],
    (11, 7): [(9, 3), (11, 2), (11, 3), (11, 5)], (11, 8): [(6, 2), (6, 6), (11, 5)],
    (12, 1): [], (12, 2): [(5, 4), (6, 2), (6, 6)], (12, 3): [(8, 6), (12, 2)], (12, 4): [(6, 4), (12, 3)],
    (12, 5): [(5, 6), (6, 4), (11, 2), (11, 5), (11, 6), (12, 3), (12, 4)],
    (12, 6): [(6, 2), (6, 4), (6, 6), (8, 6), (9, 6), (12, 2), (12, 4)], (12, 7): [(6, 6), (8, 6), (12, 2)],
    (12, 8): [(12, 5), (12, 7)],
}
LINKS = {(9, 8), (10, 7)}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


for c in SECTIONS:   # the sections of a chapter use the chapters that the chapter uses
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), (c, used)


def sections(*parts):
    """The sections named by whole chapters and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        out |= chapter(p) if isinstance(p, int) else {(p[0], s) for s in range(p[1], p[2] + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
START = [(1, 2, 3), (1, 5, 6), (2, 2, 5), (3, 2, 4)]
PATHS = {
    "milestone": sections(*START, (4, 2, 5), (6, 2, 4), (8, 2, 2), (9, 3, 3), (11, 2, 5)),
    "finite groups": sections(*START, (4, 2, 5), (4, 8, 8), (6, 2, 4), (9, 2, 2), (10, 2, 6)),
    "pictures": sections((1, 2, 7), (2, 2, 5), (3, 2, 8), (5, 2, 5), (6, 2, 7)),
    "Hopf algebras": sections(*START, 4, (6, 2, 2), (9, 2, 3), (9, 6, 6)),
    "enrichment and coends": sections((1, 2, 2), (1, 5, 5), 7, 8),
    "F25": sections(1, 2, 3, 4, 5, 6, (8, 2, 6), (9, 2, 7), (11, 4, 4), (12, 2, 2), (12, 7, 7)),
    "one semester": sections((1, 2, 7), (2, 2, 5), (3, 2, 4), (4, 2, 5), (4, 8, 8), (5, 2, 6), (6, 2, 6), (9, 2, 3),
                             (10, 2, 6)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are four columns and four rows.
W, H = 4.6, 1.0
XS = [2.6, 8.4, 14.2, 20.0]
YS = [0.8, 3.2, 5.1, 7.0]
AT = {1: (XS[0], YS[1]), 2: (XS[0], YS[2]), 3: (XS[0], YS[3]), 4: (XS[1], YS[3]), 5: (XS[1], YS[2]),
      6: (XS[1], YS[1]), 7: (XS[0], YS[0]), 8: (XS[1], YS[0]), 9: (XS[2], YS[1]), 10: (XS[2], YS[2]),
      11: (XS[3], YS[1]), 12: (XS[3], YS[2])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 2.4, 5.2, 8.5), "II": (5.8, 2.4, 11.0, 8.5), "III": (0.0, 0.0, 11.0, 2.1),
         "IV": (11.6, 2.4, 22.6, 6.6)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
GAP = 5.5   # the place of the arrow from 1 to 8, between Part I and Part II
ROUTE = {(1, 8): [(BOX[1][2] + g, YS[1]), (GAP, YS[1]), (GAP, YS[0]), (BOX[8][0] - g, YS[0])],
         (8, 11): [(BOX[8][2] + g, YS[0]), (XS[3], YS[0]), (XS[3], BOX[11][1] - g)]}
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

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts. The boxes of Chapters 10 and 11, which prove the milestone, are shaded. Part I, at "
       "the top left, is a column with Chapters 3, 2 and 1 from top to bottom. Part II, in the middle, is a column "
       "with Chapters 4, 5 and 6 from top to bottom. Part III, at the bottom, has Chapters 7 and 8 side by side. Part "
       "IV, on the right, is a square with Chapters 9 and 11 below and Chapters 10 and 12 above. Arrows go up from 1 "
       "to 2, from 2 to 3, from 9 to 10 and from 11 to 12. Arrows go right from 3 to 4, from 6 to 9 and from 9 to 11. "
       "Arrows go down from 4 to 5, from 5 to 6 and from 1 to 7. An arrow from 1 runs down between the frames of "
       "Parts I and II to 8, and one from 8 runs right below the frame of Part IV and up to 11.")


@figure("f14-front-chapter-graph", size=(FULL, 2.7), alt=ALT)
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
