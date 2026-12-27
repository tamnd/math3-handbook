"""N23, front matter, fig:n23-chapter-graph. The thirteen chapters of N23 in their five parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and only one pair of arrows crosses.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Gamma", 2: "Euler-Maclaurin", 3: "Summability", 4: "Tauberian", 5: "Expansions", 6: "Saddle points",
          7: "Hypergeometric", 8: "Orthogonal", 9: "Bessel", 10: "Laplace", 11: "Mellin, Hankel", 12: "Alternation",
          13: "Rates"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6], "III": [7, 8, 9], "IV": [10, 11], "V": [12, 13]}
MILESTONE = {4}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/81_n23.md, Section 4.
USES = {3: [2], 5: [1], 6: [1, 2, 5], 7: [1, 2, 5], 8: [1, 2, 6, 7], 9: [1], 10: [1, 2, 5, 8], 11: [1, 2, 8, 9, 10],
        13: [12]}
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
assert ARROWS == [(1, 5), (1, 9), (2, 3), (2, 6), (2, 7), (5, 6), (5, 7), (6, 8), (7, 8), (8, 10), (9, 11),
                  (10, 11), (12, 13)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use, from the plan
# docs/plan/81_n23.md. The last section of each chapter is a Link section, and no section names one.
SECTIONS = {c: 10 for c in TITLES}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [], (1, 4): [(1, 2)], (1, 5): [(1, 3)], (1, 6): [], (1, 7): [(1, 3)],
    (1, 8): [], (1, 9): [(1, 2), (1, 3), (1, 7)], (1, 10): [],
    (2, 1): [], (2, 2): [], (2, 3): [(2, 2)], (2, 4): [(2, 3)], (2, 5): [(2, 3)], (2, 6): [(2, 2), (2, 5)],
    (2, 7): [], (2, 8): [], (2, 9): [(2, 4)], (2, 10): [],
    (3, 1): [], (3, 2): [], (3, 3): [(3, 2)], (3, 4): [(3, 2)], (3, 5): [(3, 2)], (3, 6): [(3, 2)],
    (3, 7): [(3, 2)], (3, 8): [(3, 2), (3, 3)], (3, 9): [(2, 3), (3, 3), (3, 7)], (3, 10): [],
    (4, 1): [], (4, 2): [], (4, 3): [(4, 2)], (4, 4): [], (4, 5): [(4, 2), (4, 4)], (4, 6): [(4, 1), (4, 2), (4, 3), (4, 5)],
    (4, 7): [(4, 5)], (4, 8): [(4, 4), (4, 5)], (4, 9): [(4, 7)], (4, 10): [],
    (5, 1): [], (5, 2): [], (5, 3): [(5, 2)], (5, 4): [(5, 2)], (5, 5): [(1, 3), (5, 2)], (5, 6): [(1, 3), (1, 7), (5, 5)],
    (5, 7): [(5, 2)], (5, 8): [(1, 3), (5, 1), (5, 2)], (5, 9): [(5, 2)], (5, 10): [],
    (6, 1): [], (6, 2): [(5, 2), (5, 3), (5, 5)], (6, 3): [(6, 2)],
    (6, 4): [(1, 3), (5, 2), (6, 2)], (6, 5): [(6, 2)],
    (6, 6): [(1, 3), (5, 5), (6, 5)], (6, 7): [(1, 7), (6, 5), (6, 6)], (6, 8): [(1, 8), (6, 2)],
    (6, 9): [(1, 3), (2, 7), (6, 6)], (6, 10): [],
    (7, 1): [], (7, 2): [(1, 3), (1, 4), (2, 5)], (7, 3): [(7, 2)], (7, 4): [(7, 2)],
    (7, 5): [(1, 3), (7, 2), (7, 3), (7, 4)], (7, 6): [(7, 2), (7, 4)], (7, 7): [(1, 3), (5, 2), (7, 2), (7, 3)],
    (7, 8): [(1, 3), (2, 5), (7, 2)], (7, 9): [(7, 3), (7, 5)], (7, 10): [],
    (8, 1): [], (8, 2): [], (8, 3): [(8, 2)], (8, 4): [(8, 2), (8, 3)], (8, 5): [(8, 2), (8, 3), (8, 4)],
    (8, 6): [(1, 3), (8, 2)], (8, 7): [(7, 2), (8, 2)], (8, 8): [(8, 7)], (8, 9): [(2, 5), (6, 3), (8, 3), (8, 7)],
    (8, 10): [],
    (9, 1): [], (9, 2): [(1, 3)], (9, 3): [(1, 3), (1, 7), (9, 2)], (9, 4): [(1, 3), (9, 2), (9, 3)],
    (9, 5): [(9, 2), (9, 3), (9, 4)], (9, 6): [(1, 3), (9, 2), (9, 3), (9, 4)],
    (9, 7): [(1, 3), (9, 2), (9, 4), (9, 5)], (9, 8): [(9, 2), (9, 3)],
    (9, 9): [(9, 2), (9, 3), (9, 4), (9, 5), (9, 6)], (9, 10): [],
    (10, 1): [], (10, 2): [(10, 1)], (10, 3): [(10, 1), (10, 2)], (10, 4): [(10, 1)], (10, 5): [(10, 1)],
    (10, 6): [(8, 5), (10, 1), (10, 2)], (10, 7): [(10, 1), (10, 3)],
    (10, 8): [(1, 8), (5, 6), (10, 1), (10, 3), (10, 4)],
    (10, 9): [(2, 7), (10, 8)], (10, 10): [],
    (11, 1): [], (11, 2): [(1, 3)], (11, 3): [(2, 5), (11, 2)], (11, 4): [(11, 2), (11, 3)],
    (11, 5): [(2, 2), (2, 4), (2, 5), (11, 1), (11, 2), (11, 3), (11, 4)],
    (11, 6): [(1, 3), (2, 5), (11, 2), (11, 3)], (11, 7): [(8, 6), (8, 7), (9, 3)], (11, 8): [(9, 3), (10, 3)],
    (11, 9): [(2, 7), (11, 2), (11, 7)], (11, 10): [],
    (12, 1): [], (12, 2): [], (12, 3): [(12, 2)], (12, 4): [(12, 2), (12, 3)],
    (12, 5): [(12, 2), (12, 3), (12, 4)],
    (12, 6): [(12, 3)], (12, 7): [(12, 2), (12, 3)], (12, 8): [],
    (12, 9): [(12, 3), (12, 5), (12, 7)], (12, 10): [],
    (13, 1): [], (13, 2): [], (13, 3): [(12, 2), (12, 3), (13, 2)], (13, 4): [(13, 3)], (13, 5): [],
    (13, 6): [(13, 2), (13, 3), (13, 5)], (13, 7): [(13, 3), (13, 6)], (13, 8): [(12, 3)], (13, 9): [(13, 3)],
    (13, 10): [],
}
# The sections that name another section only to compare with it. A reading path need not hold the section that it
# names.
NAMED = {(1, 9): [(2, 7)], (3, 5): [(5, 1)], (5, 1): [(3, 5)], (5, 5): [(2, 5)], (7, 7): [(5, 5), (5, 8)],
         (9, 3): [(6, 7)], (9, 4): [(5, 8)], (9, 6): [(5, 8), (6, 7)], (9, 9): [(6, 7)],
         (11, 3): [(10, 4)], (11, 4): [(7, 8)], (11, 5): [(3, 9), (5, 2)],
         (12, 7): [(12, 1)], (12, 8): [(12, 2), (12, 3), (13, 9)],
         (13, 3): [(12, 5), (12, 7)], (13, 4): [(13, 6)], (13, 5): [(12, 6)], (13, 7): [(12, 6), (13, 9)], (13, 8): [(13, 3)],
         (13, 9): [(12, 8), (13, 6)]}
LINKS = {(c, 10) for c in TITLES}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert not any(SEC_USES[x] for x in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use the chapters that the chapter uses. The letters and the normalizations of the volume
# hold in every chapter, and the list does not have them.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), c


def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use. Section 10.1 has a
# definition that later sections use, Section 5.1 has the series that Section 5.8 studies, and Section 11.1 has the
# residues of Section 11.5. A path does not hold
# Section 4.1, whose formula only Section 4.6 uses.
PATHS = {
    "milestone": sections((4, 2, 2), (4, 4, 5), (4, 7, 7)),
    "prime numbers twice": sections((4, 2, 2), (4, 4, 5), (4, 7, 9)),
    "divergent series": sections((1, 3, 3), (2, 2, 3), (3, 2, 9), (5, 1, 2), (5, 8, 8)),
    "large parameter": sections((1, 3, 3), (1, 7, 7), (5, 1, 6), (5, 8, 8), (6, 2, 6)),
    "special functions": sections((1, 2, 4), (1, 7, 7), (2, 2, 3), (2, 5, 5), (5, 2, 3), (5, 5, 6), (6, 2, 3),
                                  (6, 5, 5), (7, 2, 9), (8, 2, 9), (9, 2, 9)),
    "transforms": sections((1, 2, 4), (1, 7, 8), (2, 2, 5), (2, 7, 7), (5, 2, 2), (5, 5, 6), (7, 2, 2), (8, 2, 2),
                           (8, 6, 7), (9, 2, 3), (10, 1, 5), (10, 8, 9), (11, 1, 8)),
    "approximation": sections((12, 2, 9), (13, 2, 9)),
    "N25": sections((1, 2, 4), (1, 7, 7), (2, 2, 3), (2, 5, 5), (5, 1, 8), (6, 2, 2), (6, 5, 6), (7, 2, 5),
                    (7, 7, 7), (9, 2, 4)),
    "N39": sections((12, 2, 9), (13, 2, 7), (13, 9, 9)),
    "one semester": sections((1, 2, 4), (1, 7, 7), (2, 2, 5), (3, 2, 2), (3, 4, 4), (4, 2, 2), (4, 4, 5), (4, 7, 7),
                             (5, 2, 3), (5, 5, 6), (6, 2, 2), (6, 5, 6), (7, 2, 2), (8, 2, 4), (8, 7, 7), (9, 2, 5),
                             (12, 2, 5), (13, 2, 3), (13, 5, 6)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
    assert not path & LINKS and all(s > 1 or (c, s) in {(5, 1), (10, 1), (11, 1)} for c, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are five columns and three rows.
W, H = 4.14, 1.0
XS = [2.25, 7.2, 12.15, 17.1, 22.05]
YS = [0.8, 3.4, 5.3]
AT = {3: (XS[0], YS[2]), 2: (XS[0], YS[1]), 12: (XS[0], YS[0]), 4: (XS[1], YS[2]), 1: (XS[1], YS[1]),
      13: (XS[1], YS[0]), 6: (XS[2], YS[2]), 5: (XS[2], YS[1]), 9: (XS[3], YS[2]), 8: (XS[3], YS[1]),
      7: (XS[3], YS[0]), 11: (XS[4], YS[2]), 10: (XS[4], YS[1])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 2.65, 9.45, 6.8), "II": (9.9, 2.65, 14.4, 6.8), "III": (14.85, 0.0, 19.35, 6.8),
         "IV": (19.8, 2.65, 24.3, 6.8), "V": (0.0, 0.0, 9.45, 2.1)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
G1, G2, G3 = 4.725, 9.675, 14.625   # the free columns between the first four columns of boxes
UP, DOWN, TOP = 4.35, 2.375, 6.03   # the free heights between the two upper rows, below Parts I and II, and above 6
ROUTE = {(2, 6): [(BOX[2][2] + g, YS[1] + 0.25), (G1, YS[1] + 0.25), (G1, UP), (G2 + 0.04, UP), (G2 + 0.04, YS[2]),
                  (BOX[6][0] - g, YS[2])],
         (2, 7): [(BOX[2][2] + g, YS[1] - 0.25), (G1, YS[1] - 0.25), (G1, DOWN), (G3 - 0.12, DOWN),
                  (G3 - 0.12, YS[0] - 0.25), (BOX[7][0] - g, YS[0] - 0.25)],
         (5, 7): [(BOX[5][2] + g, YS[1] - 0.25), (G3 + 0.12, YS[1] - 0.25), (G3 + 0.12, YS[0] + 0.25),
                  (BOX[7][0] - g, YS[0] + 0.25)],
         (6, 8): [(BOX[6][2] + g, YS[2]), (G3, YS[2]), (G3, YS[1] + 0.25), (BOX[8][0] - g, YS[1] + 0.25)],
         (1, 9): [(BOX[1][2] + g, YS[1] + 0.25), (G2 - 0.12, YS[1] + 0.25), (G2 - 0.12, TOP), (G3, TOP),
                  (G3, YS[2] + 0.25), (BOX[9][0] - g, YS[2] + 0.25)]}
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
CROSSINGS = [(e, f) for e in SEGS for f in SEGS if e < f for s in SEGS[e] for t in SEGS[f] if cross(*s, *t)]
assert CROSSINGS == [((1, 9), (2, 6))]   # one crossing

ALT = ("Thirteen small boxes, one for each chapter of the book, with its number and a short title, in five labeled "
       "frames for the five parts. The box of Chapter 4, which has all the sections on the shortest path to the "
       "milestone, is shaded. Part I, at the top left, has two columns: Chapter 3 above Chapter 2, and Chapter 4 above "
       "Chapter 1. Part V, below it, is a row with Chapters 12 and 13. Part II, in the middle, has Chapter 6 above "
       "Chapter 5. Part III, to its right, is a column with Chapters 9, 8 and 7 from top to bottom. Part IV, on the "
       "right, has Chapter 11 above Chapter 10. Arrows go up from 2 to 3, from 5 to 6, from 7 to 8 and from 10 to "
       "11. Arrows go right from 1 to 5, from 8 to 10, from 9 to 11 and from 12 to 13. Two arrows leave 2. One runs above "
       "Chapter 1 to 6, and one runs below Parts I and II to 7. An arrow from 5 runs down to 7, and one from 6 runs "
       "down to 8. An arrow from 1 runs above Chapter 6 to 9, and crosses the arrow from 2 to 6. No "
       "arrow touches Chapter 4.")


@figure("n23-front-chapter-graph", size=(FULL, 2.1), alt=ALT)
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
