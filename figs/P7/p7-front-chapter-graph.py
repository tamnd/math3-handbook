"""P7, front matter, fig:p7-chapter-graph. The twelve chapters of P7 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box or the name of a part, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Sufficiency", 2: "Decisions", 3: "Unbiased", 4: "Tests", 5: "M-estimators", 6: "Delta method",
          7: "Processes", 8: "Lower bounds", 9: "Many tests", 10: "Contiguity", 11: "Posteriors", 12: "Convolution"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6, 7], "III": [8, 9], "IV": [10, 11, 12]}
MILESTONE = {10, 12}   # the chapters that have the main steps to the milestone
# The chapters that each chapter uses, from docs/plan/79_p7.md, Section 4.
USES = {2: [1], 3: [1, 2], 4: [1], 5: [1, 3], 6: [3, 5], 7: [5], 8: [2, 4], 9: [4], 10: [1, 2, 3, 4, 6],
        11: [1, 2, 5, 10], 12: [2, 3, 5, 6, 10, 11]}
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
assert ARROWS == [(1, 2), (1, 4), (2, 3), (2, 8), (3, 5), (4, 8), (4, 9), (4, 10), (5, 6), (5, 7), (6, 10), (10, 11),
                  (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use. Chapters 1, 2 and 7
# end with a Link section, and no section names one.
SECTIONS = {1: 10, 2: 10, 3: 10, 4: 10, 5: 11, 6: 11, 7: 10, 8: 10, 9: 10, 10: 10, 11: 9, 12: 10}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 2), (1, 3)], (1, 5): [(1, 2), (1, 3)],
    (1, 6): [(1, 3), (1, 4), (1, 5)], (1, 7): [(1, 3), (1, 4), (1, 6)], (1, 8): [(1, 3), (1, 5), (1, 6)],
    (1, 9): [(1, 3), (1, 5)], (1, 10): [(1, 3), (1, 5)],
    (2, 1): [], (2, 2): [(1, 3)], (2, 3): [(1, 3), (2, 2)], (2, 4): [(2, 2), (2, 3)],
    (2, 5): [(2, 2), (2, 3), (2, 4)], (2, 6): [(2, 2), (2, 4)], (2, 7): [(2, 2), (2, 3), (2, 4)],
    (2, 8): [(2, 2), (2, 3), (2, 4), (2, 6)], (2, 9): [(2, 4), (2, 7)], (2, 10): [(2, 7)],
    (3, 1): [], (3, 2): [(1, 6), (2, 2)], (3, 3): [(1, 3), (1, 5), (1, 6), (3, 2)],
    (3, 4): [(1, 3), (1, 5), (2, 2)], (3, 5): [(3, 4)], (3, 6): [], (3, 7): [(2, 3), (3, 4)],
    (3, 8): [(1, 6), (3, 2)], (3, 9): [(1, 3), (1, 5), (1, 6), (3, 2)], (3, 10): [(3, 4), (3, 5), (3, 6), (3, 7)],
    (4, 1): [], (4, 2): [], (4, 3): [(1, 5), (4, 2)], (4, 4): [(1, 5), (4, 2), (4, 3)],
    (4, 5): [(1, 3), (1, 5), (1, 6), (1, 8), (4, 2), (4, 3), (4, 4)],
    (4, 6): [(1, 6), (1, 7), (1, 8), (4, 4), (4, 5)], (4, 7): [(4, 2), (4, 3)], (4, 8): [(4, 4)], (4, 9): [],
    (4, 10): [(4, 3), (4, 4), (4, 6)],
    (5, 1): [], (5, 2): [], (5, 3): [(5, 2)], (5, 4): [(3, 4), (5, 3)], (5, 5): [(1, 5), (5, 4)], (5, 6): [(5, 4)],
    (5, 7): [(5, 3)], (5, 8): [(5, 2), (5, 4)], (5, 9): [(5, 4), (5, 7), (5, 8)], (5, 10): [],
    (5, 11): [(5, 2), (5, 5), (5, 6), (5, 8)],
    (6, 1): [], (6, 2): [(5, 4)], (6, 3): [(6, 2)], (6, 4): [(3, 8), (6, 2)], (6, 5): [(6, 4)],
    (6, 6): [(3, 4), (5, 4)], (6, 7): [(5, 4), (6, 2), (6, 6)], (6, 8): [(5, 4), (6, 6)], (6, 9): [],
    (6, 10): [(6, 2)], (6, 11): [(6, 2), (6, 10)],
    (7, 1): [], (7, 2): [], (7, 3): [], (7, 4): [(7, 2), (7, 3)], (7, 5): [(7, 3), (7, 4)],
    (7, 6): [(7, 3), (7, 4), (7, 5)], (7, 7): [(5, 3), (7, 2), (7, 4)], (7, 8): [(5, 3), (7, 2), (7, 4), (7, 7)],
    (7, 9): [(7, 5)], (7, 10): [(7, 4), (7, 5)],
    (8, 1): [], (8, 2): [(2, 2)], (8, 3): [(8, 2)], (8, 4): [(2, 4), (4, 9), (8, 2)],
    (8, 5): [(8, 2), (8, 3), (8, 4)], (8, 6): [(4, 9), (8, 4)], (8, 7): [(2, 3), (8, 3), (8, 6)], (8, 8): [(8, 7)],
    (8, 9): [(8, 4)], (8, 10): [(8, 2), (8, 8)],
    (9, 1): [], (9, 2): [], (9, 3): [(9, 2)], (9, 4): [(9, 3)], (9, 5): [(9, 3), (9, 4)], (9, 6): [(9, 4), (9, 5)],
    (9, 7): [(4, 2), (9, 4), (9, 6)], (9, 8): [(9, 3)], (9, 9): [(9, 4)], (9, 10): [(9, 4), (9, 5), (9, 6)],
    (10, 1): [], (10, 2): [(4, 9)], (10, 3): [(10, 2)], (10, 4): [(10, 2), (10, 3)],
    (10, 5): [(3, 4), (4, 9), (10, 2)], (10, 6): [(10, 3), (10, 4), (10, 5)],
    (10, 7): [(3, 8), (6, 4), (6, 5), (6, 6), (10, 3), (10, 4), (10, 6)],
    (10, 8): [(1, 3), (2, 2), (10, 4), (10, 6)], (10, 9): [(6, 6), (10, 3), (10, 4), (10, 6), (10, 7), (10, 8)],
    (10, 10): [(10, 2), (10, 4), (10, 7)],
    (11, 1): [], (11, 2): [(2, 3)], (11, 3): [(1, 5), (10, 5), (11, 2)],
    (11, 4): [(10, 5), (10, 6), (11, 2), (11, 3)], (11, 5): [(5, 4), (11, 4)], (11, 6): [(5, 5), (11, 4)],
    (11, 7): [(5, 3), (5, 4), (11, 2)], (11, 8): [(11, 2), (11, 4)], (11, 9): [(11, 4), (11, 7)],
    (12, 1): [], (12, 2): [(10, 4), (10, 5), (10, 6), (12, 1)], (12, 3): [(10, 4), (10, 6), (12, 2)],
    (12, 4): [(12, 3)], (12, 5): [(2, 2), (2, 3), (12, 3), (12, 4)], (12, 6): [(10, 6), (12, 2), (12, 4), (12, 5)],
    (12, 7): [(3, 4), (3, 5), (5, 4), (5, 6), (10, 5), (11, 5), (12, 2), (12, 3), (12, 4), (12, 6)],
    (12, 8): [(2, 6), (10, 6), (12, 1), (12, 2), (12, 3), (12, 4), (12, 6)], (12, 9): [(12, 3), (12, 7), (12, 8)],
    (12, 10): [(6, 2), (10, 5), (12, 2), (12, 3), (12, 6), (12, 7)],
}
# The sections that name an earlier section only to compare with it, or that use its example again. A reader needs only
# the statement, so a reading path need not hold the section that it names.
NAMED = {(1, 5): [(1, 4)], (1, 8): [(1, 1)], (3, 1): [(1, 1)], (3, 6): [(3, 1)], (3, 10): [(1, 1)],
         (4, 1): [(1, 8)], (4, 2): [(2, 4)], (4, 7): [(3, 9), (4, 6)], (4, 8): [(4, 6)], (6, 1): [(4, 6)],
         (6, 6): [(6, 1)], (7, 2): [(5, 3)], (7, 6): [(6, 5)], (7, 7): [(5, 4), (5, 7)], (8, 1): [(4, 9)],
         (8, 6): [(8, 5)], (8, 10): [(8, 1)], (9, 3): [(9, 1)], (9, 10): [(9, 1)], (11, 9): [(11, 1)],
         (12, 2): [(3, 4), (6, 2)], (12, 3): [(10, 8)], (12, 5): [(2, 6)], (12, 7): [(5, 3)], (12, 9): [(12, 1)]}
LINKS = {(1, 10), (2, 10), (7, 10)}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use the chapters that the chapter uses.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), c


def sections(*parts):
    """The sections named by whole chapters and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        out |= chapter(p) if isinstance(p, int) else {(p[0], s) for s in range(p[1], p[2] + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
MODEL = [(1, 2, 3), (1, 5, 5)]
BAYES = [(2, 2, 3)]
LAN = [*MODEL, *BAYES, (3, 4, 4), (4, 9, 9), (10, 2, 6)]
PATHS = {
    "milestone": sections(*LAN, (12, 1, 6)),
    "exact tests": sections((1, 2, 8), (4, 2, 6), (4, 8, 8)),
    "exact estimates": sections((1, 2, 6), (2, 2, 4), (2, 6, 6), (3, 2, 9)),
    "large samples": sections(*MODEL, (2, 2, 2), (3, 4, 4), (5, 2, 11), (6, 2, 3), (6, 6, 11)),
    "empirical processes": sections((5, 2, 3), (7, 2, 9)),
    "rates": sections((1, 2, 3), (2, 2, 4), (4, 9, 9), (8, 2, 10)),
    "many tests": sections((4, 2, 2), (9, 2, 10)),
    "posteriors": sections(*LAN, (5, 2, 4), (11, 2, 5), (11, 7, 8)),
    "P15": sections(*MODEL, (2, 2, 4), (2, 6, 6), (3, 4, 4), (4, 9, 9), (5, 2, 7), (5, 10, 10), (7, 2, 4), (7, 7, 8),
                    (8, 2, 10)),
    "P16": sections(*LAN, (3, 5, 5), (5, 2, 6), (6, 2, 2), (11, 2, 5), (12, 1, 7), (12, 10, 10)),
    "P17": sections(*LAN, (2, 4, 4), (5, 2, 5), (8, 2, 8), (11, 2, 8)),
    "P18": sections((1, 2, 6), (1, 8, 8), (4, 2, 5), (4, 8, 8), (9, 2, 6)),
    "one semester": sections((1, 2, 6), (2, 2, 4), (2, 6, 6), (3, 2, 2), (3, 4, 5), (4, 2, 4), (4, 9, 9), (5, 2, 5),
                             (6, 2, 3), (6, 6, 6), (10, 2, 6), (12, 1, 6)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
# The milestone path has 18 sections, and only one of them is in Chapter 3 and one in Chapter 4, as the caption says.
assert len(PATHS["milestone"]) == 18
assert [len([x for x in PATHS["milestone"] if x[0] == c]) for c in (3, 4)] == [1, 1]

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are five columns and four rows.
W, H = 4.0, 1.0
XS = [2.25, 7.2, 12.15, 17.1, 22.05]
YS = [0.8, 3.25, 5.15, 7.05]
AT = {1: (XS[0], YS[1]), 2: (XS[0], YS[2]), 3: (XS[1], YS[2]), 4: (XS[1], YS[1]),
      5: (XS[2], YS[2]), 6: (XS[3], YS[2]), 7: (XS[2], YS[3]), 8: (XS[1], YS[0]), 9: (XS[2], YS[0]),
      10: (XS[4], YS[1]), 11: (XS[4], YS[2]), 12: (XS[4], YS[3])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 2.3, 9.45, 6.65), "II": (9.9, 4.2, 19.35, 8.55), "III": (4.95, -0.15, 14.4, 2.1),
         "IV": (19.8, 2.3, 24.3, 8.55)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LEFT = -0.45   # the place of the arrow from 2 to 8, to the left of Part I
ROUTE = {(2, 8): [(BOX[2][0] - g, YS[2]), (LEFT, YS[2]), (LEFT, YS[0]), (BOX[8][0] - g, YS[0])],
         (4, 8): [(XS[1] + 1.2, BOX[4][1] - g), (XS[1] + 1.2, BOX[8][3] + g)],   # to the right of the words "Part III"
         (4, 9): [(BOX[4][2] + g, YS[1] - 0.25), (XS[2], YS[1] - 0.25), (XS[2], BOX[9][3] + g)],
         (4, 10): [(BOX[4][2] + g, YS[1]), (BOX[10][0] - g, YS[1])],
         (6, 10): [(XS[3], BOX[6][1] - g), (XS[3], YS[1] + 0.3), (BOX[10][0] - g, YS[1] + 0.3)]}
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
LABEL = {p: (f[0] + 0.2, f[3] - 0.7, f[0] + 2.7, f[3] - 0.1) for p, f in FRAME.items()}   # the names of the parts
assert not any(meets(p, q, r) for segs in SEGS.values() for p, q in segs for r in LABEL.values())
assert not any(cross(*s, *t) for e in SEGS for f in SEGS if e < f for s in SEGS[e] for t in SEGS[f])

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in four labeled "
       "frames for the four parts. The boxes of Chapters 10 and 12, with the main steps to the milestone, are shaded. "
       "Part I, on the left, is a square with Chapters 2 and 3 above and Chapters 1 and 4 below. Part II, in the "
       "middle at the top, has Chapters 5 and 6 side by side and Chapter 7 above 5. Part III, at the bottom, has "
       "Chapters 8 and 9 side by side, under 4 and 5. Part IV, on the right, is a column with Chapters 12, 11 and 10 "
       "from top to bottom. Arrows go up from 1 to 2, from 5 to 7, from 10 to 11 and from 11 to 12. Arrows go right "
       "from 1 to 4, from 2 to 3, from 3 to 5, from 5 to 6 and from 4 to 10. An arrow goes down from 4 to 8. An arrow "
       "from 4 runs right and then down to 9, and one from 6 runs down and then right to 10. An arrow from 2 runs "
       "around the left side of Part I down to 8.")


@figure("p7-front-chapter-graph", size=(FULL, 2.7), alt=ALT)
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
