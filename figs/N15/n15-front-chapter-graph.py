"""N15, front matter, fig:n15-chapter-graph. The twelve chapters of N15 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Holomorphy", 2: "Hartogs", 3: "Hulls", 4: "Levi's test", 5: "Estimates", 6: "Levi problem", 7: "Germs",
          8: "Analytic sets", 9: "Oka's theorem", 10: "Stein", 11: "Bergman", 12: "Extension"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8, 9, 10], "IV": [11, 12]}
MILESTONE = {1, 2, 3, 4, 5, 6}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/88_n15.md, Section 4.
USES = {
    2: [1], 3: [1, 2], 4: [1, 3], 5: [1, 2, 4], 6: [1, 2, 3, 4, 5], 7: [1], 8: [1, 2, 7], 9: [1, 7, 8],
    10: [1, 2, 3, 5, 7, 8, 9], 11: [1, 2, 4, 5], 12: [1, 4, 5, 6, 7, 8, 9, 11],
}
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
assert ARROWS == [
    (1, 2), (1, 7), (2, 3), (2, 8), (3, 4), (4, 5), (5, 6), (5, 10), (5, 11), (6, 12), (7, 8), (8, 9), (9, 10),
    (9, 12), (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that the definitions and proofs of a section use, from the table of
# docs/plan/88_n15.md, Section 4. An opening section uses none, and no later section uses it.
SECTIONS = {1: 8, 2: 9, 3: 8, 4: 8, 5: 9, 6: 8, 7: 8, 8: 9, 9: 9, 10: 9, 11: 9, 12: 9}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [(1, 3)], (1, 5): [(1, 3), (1, 4)], (1, 6): [(1, 3)],
    (1, 7): [(1, 3), (1, 6)], (1, 8): [(1, 4), (1, 5), (1, 6)],
    (2, 1): [], (2, 2): [(1, 3), (1, 5)], (2, 3): [(1, 2), (1, 4), (1, 5), (2, 2)], (2, 4): [],
    (2, 5): [(1, 3), (1, 5), (1, 7), (2, 4)], (2, 6): [(1, 5), (1, 7), (2, 2), (2, 5)],
    (2, 7): [(1, 3), (1, 5), (1, 6), (2, 2)], (2, 8): [(1, 4), (1, 5), (1, 7), (2, 4)], (2, 9): [(1, 7), (2, 2)],
    (3, 1): [], (3, 2): [(1, 3), (1, 5)], (3, 3): [(1, 5), (3, 2)], (3, 4): [(1, 2), (1, 4), (1, 5), (3, 3)],
    (3, 5): [(1, 4), (1, 5), (3, 2), (3, 3), (3, 4)], (3, 6): [(1, 5), (2, 2), (3, 2), (3, 3), (3, 4), (3, 5)],
    (3, 7): [(1, 4), (2, 3), (3, 3), (3, 5)], (3, 8): [(1, 4), (1, 6), (3, 3), (3, 6)],
    (4, 1): [], (4, 2): [], (4, 3): [(1, 2), (1, 3), (1, 4), (4, 2)], (4, 4): [(1, 6), (1, 7), (4, 2)],
    (4, 5): [(3, 2), (3, 3), (3, 5), (4, 4)], (4, 6): [(4, 4), (4, 5)], (4, 7): [(1, 6), (4, 4), (4, 5)],
    (4, 8): [(3, 6), (4, 2), (4, 4), (4, 5)],
    (5, 1): [], (5, 2): [], (5, 3): [(5, 2)], (5, 4): [(1, 7), (5, 2)], (5, 5): [(5, 4)], (5, 6): [(5, 4), (5, 5)],
    (5, 7): [(4, 4), (4, 6), (5, 2), (5, 4), (5, 5), (5, 6)],
    (5, 8): [(1, 7), (4, 6), (5, 2), (5, 4), (5, 5), (5, 6), (5, 7)],
    (5, 9): [(1, 4), (2, 8), (4, 4), (4, 5), (4, 6), (5, 4), (5, 7)],
    (6, 1): [], (6, 2): [(1, 4), (1, 7), (4, 4), (4, 5), (4, 6), (5, 9)],
    (6, 3): [(3, 3), (3, 5), (4, 5), (4, 6), (4, 7), (6, 2)], (6, 4): [(3, 6), (4, 5), (4, 6), (4, 8), (6, 3)],
    (6, 5): [(1, 4), (3, 8), (4, 6), (5, 9), (6, 2), (6, 3)],
    (6, 6): [(1, 4), (1, 7), (2, 9), (3, 2), (4, 6), (5, 7), (5, 9)], (6, 7): [(5, 9), (6, 6)], (6, 8): [],
    (7, 1): [], (7, 2): [(1, 3), (1, 4), (1, 5)], (7, 3): [(1, 3), (1, 5), (7, 2)],
    (7, 4): [(1, 4), (1, 5), (7, 2), (7, 3)], (7, 5): [(1, 5), (7, 2), (7, 3), (7, 4)],
    (7, 6): [(1, 5), (7, 2), (7, 3), (7, 4), (7, 5)], (7, 7): [(1, 6), (7, 3), (7, 4), (7, 5)],
    (7, 8): [(7, 2), (7, 3), (7, 4), (7, 5)],
    (8, 1): [], (8, 2): [(1, 5), (1, 6), (7, 2), (7, 5), (7, 6)],
    (8, 3): [(1, 5), (1, 6), (7, 2), (7, 3), (7, 4), (7, 5), (7, 7), (8, 2)],
    (8, 4): [(1, 5), (2, 7), (7, 3), (7, 5), (7, 7), (7, 8), (8, 2)], (8, 5): [(8, 2), (8, 4)],
    (8, 6): [(7, 5), (8, 2), (8, 4), (8, 5)], (8, 7): [(1, 3), (1, 5), (2, 7), (7, 8), (8, 2), (8, 4), (8, 6)],
    (8, 8): [(7, 3), (7, 4), (7, 7), (8, 2), (8, 4), (8, 6), (8, 7)], (8, 9): [(8, 7), (8, 8)],
    (9, 1): [], (9, 2): [], (9, 3): [(7, 2), (7, 3), (7, 4), (9, 2)], (9, 4): [(7, 5), (8, 2), (9, 2), (9, 3)],
    (9, 5): [(7, 3), (7, 4), (8, 2), (8, 4), (8, 5), (9, 2), (9, 3), (9, 4)],
    (9, 6): [(1, 6), (8, 2), (8, 4), (8, 6), (9, 4), (9, 5)], (9, 7): [(7, 3), (7, 8), (8, 8), (9, 2), (9, 4), (9, 6)],
    (9, 8): [(7, 5), (9, 2), (9, 4)], (9, 9): [],
    (10, 1): [], (10, 2): [(1, 5), (1, 6), (1, 7)], (10, 3): [(1, 6), (3, 3), (3, 5), (10, 2)],
    (10, 4): [(1, 4), (1, 7), (2, 2), (2, 3), (2, 8), (5, 8), (5, 9), (10, 2)], (10, 5): [(1, 3), (1, 4), (1, 5)],
    (10, 6): [(9, 2), (9, 4), (10, 4), (10, 5)],
    (10, 7): [(1, 4), (1, 6), (7, 6), (9, 4), (9, 5), (9, 6), (10, 3), (10, 5), (10, 6)],
    (10, 8): [(1, 6), (3, 5), (8, 2), (9, 2), (9, 4), (9, 5), (10, 2), (10, 3), (10, 4), (10, 6), (10, 7)], (10, 9): [],
    (11, 1): [], (11, 2): [(1, 3), (1, 4), (1, 5), (1, 6), (4, 4)], (11, 3): [(2, 3), (11, 2)],
    (11, 4): [(1, 4), (4, 4), (11, 2)], (11, 5): [(1, 6), (4, 7), (5, 9), (11, 2), (11, 3)],
    (11, 6): [(1, 3), (1, 7), (4, 7)], (11, 7): [(1, 5), (2, 4), (2, 5), (11, 6)],
    (11, 8): [(1, 5), (1, 6), (2, 4), (4, 7), (11, 6), (11, 7)], (11, 9): [(11, 6)],
    (12, 1): [], (12, 2): [(4, 2), (4, 4)], (12, 3): [], (12, 4): [(5, 2), (5, 4), (5, 7)],
    (12, 5): [(1, 4), (1, 5), (4, 4), (4, 5), (4, 6), (5, 7), (5, 9), (12, 2), (12, 3), (12, 4)],
    (12, 6): [(4, 7), (11, 2), (11, 3), (12, 2), (12, 5)],
    (12, 7): [(1, 4), (4, 4), (7, 2), (7, 6), (8, 2), (11, 2), (12, 5)],
    (12, 8): [(1, 4), (4, 2), (4, 4), (5, 9), (6, 6), (7, 5), (7, 6), (9, 4), (12, 2), (12, 5), (12, 7)],
    (12, 9): [(1, 4), (1, 5), (4, 2), (4, 4), (11, 2), (12, 2), (12, 5)],
}
# The sections that name another section only to compare with it. A reading path need not hold the section that it
# names.
NAMED = {
    (1, 1): [(4, 3)], (1, 6): [(8, 3)], (2, 8): [(6, 5)], (2, 9): [(2, 3)], (3, 8): [(6, 5)], (4, 5): [(6, 3)],
    (5, 1): [(2, 4)], (5, 3): [(5, 9)], (5, 4): [(5, 9)], (6, 4): [(6, 6)], (6, 8): [(5, 9)], (9, 9): [(9, 7)],
    (10, 1): [(6, 6), (6, 7)], (10, 9): [(6, 3)], (11, 2): [(5, 4)], (11, 4): [(1, 8)], (12, 1): [(6, 6)],
    (12, 2): [(6, 6)], (12, 9): [(12, 6)],
}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(s == 1 for us in SEC_USES.values() for _, s in us)   # no section uses an opening section
assert not any(SEC_USES[c, 1] for c in SECTIONS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


# The sections of a chapter use the chapters that the chapter uses. Section 1.2 fixes the letters of the whole book. The
# list has it only where a section needs nothing else before it.
for c in SECTIONS:
    used = {u for x in chapter(c) for u, _ in SEC_USES[x]} - {c}
    assert used == set(USES.get(c, [])), c


def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections(
        (1, 2, 7), (2, 4, 4), (2, 8, 8), (3, 2, 5), (4, 2, 2), (4, 4, 7), (5, 2, 2), (5, 4, 7), (5, 9, 9), (6, 2, 3)),
    "extension": sections(
        (1, 2, 8), (2, 2, 7), (2, 9, 9), (4, 2, 3)),
    "Levi and Cousin": sections(
        (1, 2, 7), (2, 2, 2), (2, 4, 4), (2, 8, 9), (3, 2, 6), (3, 8, 8), (4, 2, 2), (4, 4, 8), (5, 2, 2), (5, 4, 7),
        (5, 9, 9), (6, 2, 7)),
    "analytic sets": sections(
        (1, 2, 6), (2, 2, 2), (2, 7, 7), (7, 2, 8), (8, 2, 8)),
    "Theorems A and B": sections(
        (1, 2, 7), (2, 2, 4), (2, 7, 8), (3, 2, 5), (4, 2, 2), (4, 4, 6), (5, 2, 2), (5, 4, 9), (7, 2, 8), (8, 2, 2),
        (8, 4, 6), (9, 2, 6), (10, 2, 8)),
    "Bergman kernels": sections(
        (1, 2, 7), (2, 2, 4), (2, 8, 8), (3, 2, 5), (4, 2, 2), (4, 4, 7), (5, 2, 2), (5, 4, 7), (5, 9, 9),
        (11, 2, 5)),
    "functions on the boundary": sections(
        (1, 2, 7), (2, 4, 5), (3, 2, 5), (4, 2, 2), (4, 4, 5), (4, 7, 7), (11, 6, 9)),
    "extension theorem": sections(
        (1, 2, 7), (2, 2, 4), (2, 8, 8), (3, 2, 5), (4, 2, 2), (4, 4, 7), (5, 2, 2), (5, 4, 7), (5, 9, 9),
        (11, 2, 3), (12, 2, 6), (12, 9, 9)),
    "singular weights": sections(
        (1, 2, 7), (2, 2, 2), (2, 4, 4), (2, 8, 9), (3, 2, 5), (4, 2, 2), (4, 4, 6), (5, 2, 2), (5, 4, 7), (5, 9, 9),
        (6, 6, 6), (7, 2, 6), (8, 2, 2), (9, 2, 4), (11, 2, 2), (12, 2, 5), (12, 7, 8)),
    "one semester": sections(
        (1, 2, 8), (2, 2, 6), (2, 8, 9), (3, 2, 6), (3, 8, 8), (4, 2, 7), (5, 2, 2), (5, 4, 7), (5, 9, 9), (6, 2, 3),
        (6, 5, 6), (7, 2, 5), (11, 2, 4)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
    assert all(s > 1 for _, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are five columns and three rows.
W, H = 4.0, 1.0
XS = [2.25, 7.2, 12.15, 17.1, 22.05]
YS = [0.7, 2.55, 5.65]
AT = {1: (XS[0], YS[0]), 2: (XS[0], YS[1]), 3: (XS[0], YS[2]), 4: (XS[1], YS[2]), 5: (XS[2], YS[2]), 6: (XS[3], YS[2]),
      7: (XS[1], YS[0]), 8: (XS[1], YS[1]), 9: (XS[2], YS[1]), 10: (XS[3], YS[1]), 11: (XS[4], YS[1]),
      12: (XS[4], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.05, 4.5, 6.85), "II": (4.95, 4.95, 19.35, 6.85), "III": (4.95, -0.05, 19.35, 3.75),
         "IV": (19.8, -0.05, 24.3, 3.75)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
HIGH, LOW = 4.55, 4.15   # the heights of the arrows from 5 to 11 and to 10, between Part II and Parts III and IV
EDGE = 24.65             # the place of the arrow from 6 to 12, on the right of Part IV
ROUTE = {(5, 10): [(AT[5][0] - 0.6, BOX[5][1] - g), (AT[5][0] - 0.6, LOW), (AT[10][0], LOW),
                   (AT[10][0], BOX[10][3] + g)],
         (5, 11): [(AT[5][0] + 0.6, BOX[5][1] - g), (AT[5][0] + 0.6, HIGH), (AT[11][0] + 1, HIGH),
                   (AT[11][0] + 1, BOX[11][3] + g)],
         (6, 12): [(BOX[6][2] + g, YS[2]), (EDGE, YS[2]), (EDGE, YS[0]), (BOX[12][2] + g, YS[0])],
         (9, 12): [(AT[9][0], BOX[9][1] - g), (AT[9][0], YS[0]), (BOX[12][0] - g, YS[0])]}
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
       "frames for the four parts. The boxes of Chapters 1 to 6, which have sections on the shortest path to the "
       "milestone, are shaded. Part I, on the left, is a column with Chapters 3, 2 and 1 from top to bottom. Part II, at "
       "the top on the right of it, is a row with Chapters 4, 5 and 6 from left to right. Part III, below Part II, has "
       "Chapters 8, 9 and 10 in a row and Chapter 7 below Chapter 8. Part IV, on the right, has Chapter 11 above "
       "Chapter 12. Arrows go up from 1 to 2, from 2 to 3 and from 7 to 8. Arrows go right from 1 to 7, from 2 to 8, "
       "from 3 to 4, from 4 to 5, from 5 to 6, from 8 to 9 and from 9 to 10. Two arrows from 5 run between the parts, "
       "one down to 10 and one down to 11. An arrow from 6 runs around Part IV on the right to 12. An arrow from 9 runs "
       "below 10 to 12, and an arrow goes down from 11 to 12.")


@figure("n15-front-chapter-graph", size=(FULL, 2.1), alt=ALT)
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
