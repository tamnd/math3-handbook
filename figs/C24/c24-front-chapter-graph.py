"""C24, front matter, fig:c24-chapter-graph. The twelve chapters of C24 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Feedback", 2: "Controllability", 3: "Observability", 4: "Stabilization", 5: "Lyapunov",
          6: "Riccati", 7: "Kalman filter", 8: "Frequencies", 9: "Pontryagin", 10: "Bellman", 11: "Brackets",
          12: "Heat and waves"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6, 7, 8], "III": [9, 10], "IV": [11, 12]}
MILESTONE = {1, 9}   # the chapters with sections on the shortest path to the milestone

# The sections of each chapter, and the sections that each section uses in a statement or a proof. The uses come
# from docs/plan/106_c24.md, Section 4, and Section 1.4 also uses Section 1.3, as the text of Chapter 1 does.
SECTIONS = {1: 8, 2: 8, 3: 8, 4: 8, 5: 8, 6: 9, 7: 8, 8: 8, 9: 8, 10: 9, 11: 8, 12: 9}
DIRECT = {
    (1, 3): [(1, 2)], (1, 4): [(1, 2), (1, 3)], (1, 5): [(1, 2)], (1, 7): [(1, 2)],
    (2, 2): [(1, 2)], (2, 3): [(2, 2)], (2, 4): [(2, 3)], (2, 5): [(2, 3)], (2, 6): [(1, 3), (2, 2), (2, 3)],
    (2, 7): [(2, 3), (2, 4)], (2, 8): [(2, 2), (2, 3)],
    (3, 2): [(1, 2)], (3, 3): [(2, 2), (2, 3), (3, 2)], (3, 4): [(2, 4), (3, 3)], (3, 5): [(2, 4), (3, 2), (3, 3)],
    (3, 6): [(2, 3), (2, 5), (3, 2), (3, 5)], (3, 7): [(3, 6)], (3, 8): [(3, 2), (3, 4)],
    (4, 2): [(2, 5)], (4, 3): [(2, 4), (4, 2)], (4, 4): [(2, 3), (2, 4), (2, 8), (4, 3)], (4, 5): [(3, 4), (4, 4)],
    (4, 6): [(1, 6)], (4, 7): [(4, 4)], (4, 8): [(1, 2), (4, 4)],
    (5, 3): [(1, 6)], (5, 4): [(1, 2), (5, 2)], (5, 5): [(5, 2)], (5, 6): [(4, 7), (5, 2)],
    (6, 2): [(1, 2)], (6, 3): [(6, 2)], (6, 4): [(3, 4), (4, 4), (6, 2)], (6, 5): [(4, 4), (6, 3), (6, 4)],
    (6, 6): [(3, 4), (6, 4)], (6, 7): [(3, 4), (6, 4)], (6, 8): [(3, 4), (4, 4), (6, 2)], (6, 9): [(6, 8)],
    (7, 3): [(7, 2)], (7, 4): [(6, 8), (7, 3)], (7, 5): [(6, 8), (7, 3)], (7, 6): [(1, 6), (4, 5), (6, 4)],
    (7, 7): [(6, 2), (7, 3)], (7, 8): [(7, 2), (7, 3)],
    (8, 2): [(3, 5), (3, 6), (4, 5)], (8, 3): [(3, 6), (8, 2)], (8, 4): [(3, 5)], (8, 5): [(6, 5), (8, 2), (8, 4)],
    (8, 6): [(8, 2), (8, 4)], (8, 7): [(8, 2), (8, 4)], (8, 8): [(6, 4), (6, 7), (8, 3), (8, 5)],
    (9, 2): [(1, 2)], (9, 3): [(1, 2), (1, 3)], (9, 4): [(9, 2), (9, 3)], (9, 5): [(2, 3)], (9, 6): [(9, 5)],
    (9, 7): [(1, 2), (1, 3), (9, 5)], (9, 8): [(6, 2), (9, 4), (9, 7)],
    (10, 2): [(1, 2), (1, 3)], (10, 3): [(10, 2)], (10, 4): [(10, 2), (10, 3)], (10, 5): [(10, 2), (10, 4)],
    (10, 6): [(1, 3), (9, 2), (10, 5)], (10, 7): [(10, 4)], (10, 8): [(10, 5)],
    (11, 3): [(11, 2)], (11, 4): [(11, 3)], (11, 5): [(9, 4), (9, 7), (11, 4)], (11, 6): [(11, 3), (11, 4)],
    (11, 7): [(5, 2)], (11, 8): [(1, 3), (2, 6)],
    (12, 3): [(12, 2)], (12, 4): [(12, 3)], (12, 6): [(12, 3), (12, 5)], (12, 7): [(12, 6)],
    (12, 8): [(2, 4), (4, 3), (12, 6)],
}
SEC_USES = {(c, s): DIRECT.get((c, s), []) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert set(DIRECT) <= set(SEC_USES)
# These sections use only earlier volumes, or prove nothing.
assert {x for x, us in SEC_USES.items() if not us and x[1] > 1} == {
    (1, 2), (1, 6), (1, 8), (5, 2), (5, 7), (5, 8), (7, 2), (10, 9), (11, 2), (12, 2), (12, 5), (12, 9)}

# The sections that name another section only to compare with it or to point to it. A reading path need not hold
# the section that it names. Section 1.8 names all chapters, and Sections 3.3, 6.5, 7.6, 9.8 and 10.1 name whole
# chapters in the same way.
NAMED = {
    (2, 6): [(11, 8)], (4, 3): [(6, 5)], (5, 7): [(11, 7)], (6, 7): [(7, 6)], (8, 2): [(6, 4)], (10, 3): [(6, 2)],
    (11, 2): [(2, 3)], (11, 7): [(5, 7)], (12, 3): [(3, 3)], (12, 7): [(2, 3)],
}
assert not any(s == 1 for us in SEC_USES.values() for _, s in us)   # no section uses an opening section
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)

# The chapters that each chapter uses, from the sections.
USES = {}
for (c, s), us in SEC_USES.items():
    USES.setdefault(c, set()).update(u for u, _ in us if u != c)
assert USES == {1: set(), 2: {1}, 3: {1, 2}, 4: {1, 2, 3}, 5: {1, 4}, 6: {1, 3, 4}, 7: {1, 4, 6}, 8: {3, 4, 6},
                9: {1, 2, 6}, 10: {1, 9}, 11: {1, 2, 5, 9}, 12: {2, 4}}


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
    (1, 2), (2, 3), (3, 4), (4, 5), (4, 6), (4, 12), (5, 11), (6, 7), (6, 8), (6, 9), (9, 10), (9, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows


def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections(
        (1, 2, 3), (9, 2, 4)),
    "one semester": sections(
        (1, 2, 6), (2, 2, 5), (2, 8, 8), (3, 2, 4), (4, 2, 5), (4, 7, 7), (5, 2, 2), (5, 5, 6), (6, 2, 4),
        (6, 8, 8), (7, 2, 5), (9, 2, 6)),
    "linear systems": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 8), (4, 2, 8), (6, 2, 7)),
    "nonlinear systems": sections(
        (1, 2, 3), (1, 6, 6), (2, 2, 6), (2, 8, 8), (4, 2, 4), (4, 7, 7), (5, 2, 8), (11, 2, 4), (11, 7, 8)),
    "noise": sections(
        (1, 2, 6), (2, 2, 5), (2, 8, 8), (3, 2, 4), (4, 2, 5), (6, 2, 2), (6, 4, 4), (6, 8, 8), (7, 2, 8)),
    "loops and wrong models": sections(
        (1, 2, 2), (2, 2, 5), (2, 8, 8), (3, 2, 6), (4, 2, 5), (6, 2, 5), (6, 7, 7), (8, 2, 8)),
    "optimal control": sections(
        (1, 2, 3), (2, 2, 3), (6, 2, 2), (9, 2, 8), (10, 2, 9)),
    "strings and rods": sections(
        (1, 2, 2), (2, 2, 5), (4, 2, 3), (12, 2, 9)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
    assert path <= set(SEC_USES) and all(s > 1 for _, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are five columns and three
# rows: Part I on top, Part II in the middle, and Parts III and IV side by side at the bottom.
W, H = 4.0, 1.0
XS = [2.25, 7.0, 11.75, 16.5, 21.25]
YS = [0.7, 3.6, 6.5]
AT = {1: (XS[0], YS[2]), 2: (XS[1], YS[2]), 3: (XS[2], YS[2]), 4: (XS[3], YS[2]),
      8: (XS[0], YS[1]), 7: (XS[1], YS[1]), 6: (XS[2], YS[1]), 5: (XS[3], YS[1]),
      10: (XS[1], YS[0]), 9: (XS[2], YS[0]), 11: (XS[3], YS[0]), 12: (XS[4], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 5.8, 18.75, 7.7), "II": (0.0, 2.5, 18.75, 4.8), "III": (4.75, -0.05, 14.0, 1.9),
         "IV": (14.25, -0.05, 23.5, 1.9)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters and no other box
    f = FRAME[p]
    inside = {n for n, b in BOX.items() if f[0] < b[0] and b[2] < f[2] and f[1] < b[1] and b[3] < f[3]}
    assert inside == set(chs), p
for p in FRAME:   # no two frames overlap
    for q in FRAME:
        if p < q:
            a, b = FRAME[p], FRAME[q]
            assert a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1], (p, q)

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
MID_I = 5.3    # the arrow from 4 to 6 turns in the space between the frames of Parts I and II
MID_II = 2.75  # the arrow from 6 to 8 runs below the boxes of Part II
ROUTE = {
    (4, 6): [(AT[4][0] - 1.2, BOX[4][1] - g), (AT[4][0] - 1.2, MID_I), (AT[6][0], MID_I), (AT[6][0], BOX[6][3] + g)],
    (6, 8): [(AT[6][0] - 1.2, BOX[6][1] - g), (AT[6][0] - 1.2, MID_II), (AT[8][0], MID_II),
             (AT[8][0], BOX[8][1] - g)],
    (4, 12): [(BOX[4][2] + g, AT[4][1]), (AT[12][0], AT[4][1]), (AT[12][0], BOX[12][3] + g)],
}
# The arrows from 4 to 5 and from 5 to 11 run right of the center, so that they keep clear of the label of Part IV.
XR = XS[3] + 0.9
ROUTE[4, 5] = [(XR, BOX[4][1] - g), (XR, BOX[5][3] + g)]
ROUTE[5, 11] = [(XR, BOX[5][1] - g), (XR, BOX[11][3] + g)]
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
assert set(ROUTE) == set(ARROWS)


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
       "frames for the four parts. The boxes of Chapters 1 and 9, which hold the shortest path to the milestone, are "
       "shaded. The frame of Part I is on top, with Chapters 1, 2, 3 and 4 in a row from left to right. The frame of "
       "Part II is below it, with Chapters 8, 7, 6 and 5 from left to right, so that 6 is below 3 and 5 is below 4. "
       "At the bottom the frame of Part III has Chapters 10 and 9, with 9 below 6, and the frame of Part IV on its "
       "right has Chapters 11 and 12, with 11 below 5. Arrows go right from 1 to 2, 2 to 3 and 3 to 4. Arrows go "
       "down from 4 to 5, from 5 to 11 and from 6 to 9. An arrow from 4 turns left and goes down into 6. From 6 "
       "arrows go left to 7 and, below the row, to 8. From 9 arrows go left to 10 and right to 11. A long arrow from "
       "4 goes right and then down to 12.")


@figure("c24-front-chapter-graph", size=(FULL, 2.0), alt=ALT)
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
