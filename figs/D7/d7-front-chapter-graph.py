"""D7, front matter, fig:d7-chapter-graph. The twelve chapters of D7 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses something of the first. The program has the
list of these uses, checks that they form no cycle, and draws only the arrows that do not follow from a chain of others
(the transitive reduction). It checks that the drawn arrows give back every use. It also checks the reading paths of
the front matter section by section: each path contains every section that its sections use, except for one exercise of
Chapter 6 that the text names. NAMED has the sections that name an earlier result only to compare with it, or as a
reason for a question. These give no arrow, and a path can leave them out. Last it checks the drawing: no arrow runs
through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Stability", 2: "Erdős-Stone", 3: "Bipartite Turán", 4: "Regularity lemma", 5: "Removal lemmas",
          6: "Set systems", 7: "Sunflowers", 8: "Linear algebra", 9: "Polynomials", 10: "Flag algebras",
          11: "Graph limits", 12: "Containers"}
PARTS = {"I": [1, 2, 3], "II": [4, 5], "III": [6, 7, 8, 9], "IV": [10, 11, 12]}
MILESTONE = {12}   # the chapter that has the milestone
# The chapters that each chapter uses, from the references in the text of the finished chapters. Chapters 7 and 8 need
# only the words of Section 6.1.
USES = {5: [1, 2, 4], 7: [6], 8: [6], 10: [2, 6], 11: [1, 4, 5], 12: [1, 2, 5]}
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
assert ARROWS == [(1, 5), (2, 5), (2, 10), (4, 5), (5, 11), (5, 12), (6, 7), (6, 8), (6, 10)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it.
SECTIONS = {1: 8, 2: 9, 3: 9, 4: 8, 5: 9, 6: 9, 7: 9, 8: 9, 9: 9, 10: 9, 11: 9, 12: 9}
SEC_USES = {
    (1, 3): [(1, 1)], (1, 4): [(1, 1), (1, 3)], (1, 5): [(1, 1), (1, 3), (1, 4)], (1, 6): [(1, 1), (1, 5)],
    (1, 7): [(1, 1), (1, 4)], (1, 8): [(1, 1), (1, 3), (1, 4), (1, 7)],
    (2, 4): [(2, 2), (2, 3)], (2, 5): [(2, 2), (2, 3), (2, 4)], (2, 6): [(2, 1), (2, 2), (2, 4)], (2, 7): [(2, 2)],
    (2, 8): [(2, 2), (2, 3), (2, 4), (2, 7)], (2, 9): [(2, 2), (2, 7)],
    (3, 3): [(3, 1), (3, 2)], (3, 4): [(3, 2)], (3, 5): [(3, 1)], (3, 6): [(3, 1), (3, 3), (3, 4), (3, 5)],
    (3, 7): [(3, 4), (3, 5), (3, 6)], (3, 8): [(3, 2), (3, 7)], (3, 9): [(3, 1), (3, 3), (3, 4), (3, 5), (3, 6)],
    (4, 5): [(4, 3), (4, 4)], (4, 6): [(4, 3), (4, 4), (4, 5)], (4, 7): [(4, 2), (4, 6)],
    (4, 8): [(4, 2), (4, 3), (4, 4)],
    (5, 2): [(4, 2), (4, 4)], (5, 3): [(5, 1), (5, 2)], (5, 4): [(5, 2), (5, 3)],
    (5, 5): [(2, 2), (4, 2), (4, 4), (5, 2)], (5, 6): [(1, 5), (2, 3), (2, 4), (2, 6), (5, 2), (5, 5)],
    (5, 8): [(5, 2), (5, 5)], (5, 9): [(5, 1), (5, 3), (5, 8)],
    (6, 4): [(6, 1)], (6, 5): [(6, 1), (6, 4)], (6, 6): [(6, 1)], (6, 7): [(6, 4), (6, 6)], (6, 8): [(6, 1)],
    (6, 9): [(6, 3), (6, 4), (6, 5), (6, 6)],
    (7, 1): [(6, 1)], (7, 3): [(7, 1)], (7, 5): [(7, 1)], (7, 6): [(7, 1), (7, 2), (7, 3)], (7, 7): [(7, 1), (7, 6)],
    (7, 9): [(7, 1), (7, 8)],
    (8, 1): [(6, 1)], (8, 3): [(8, 1)], (8, 4): [(8, 1)], (8, 5): [(8, 2), (8, 4)], (8, 7): [(8, 5)],
    (8, 8): [(8, 1)], (8, 9): [(8, 2), (8, 5), (8, 6), (8, 7), (8, 8)],
    (9, 4): [(9, 1)], (9, 5): [(9, 1), (9, 4)], (9, 6): [(9, 4), (9, 5)], (9, 7): [(9, 1), (9, 5)],
    (9, 8): [(9, 1), (9, 4), (9, 5), (9, 6), (9, 7)], (9, 9): [(9, 1), (9, 5), (9, 7)],
    (10, 3): [(2, 4), (10, 2)], (10, 4): [(10, 1), (10, 2), (10, 3)], (10, 5): [(10, 2), (10, 3), (10, 4)],
    (10, 6): [(10, 2), (10, 3), (10, 4), (10, 5)], (10, 7): [(6, 7), (10, 4)],
    (10, 8): [(2, 3), (2, 7), (10, 2), (10, 5)], (10, 9): [(10, 2), (10, 3), (10, 4), (10, 5), (10, 6)],
    (11, 1): [(4, 5), (4, 7)], (11, 2): [(4, 5), (4, 7), (11, 1)], (11, 3): [(4, 7), (11, 1), (11, 2)],
    (11, 4): [(4, 6), (11, 3)], (11, 5): [(11, 3), (11, 4)],
    (11, 6): [(1, 5), (4, 7), (5, 5), (11, 3), (11, 4), (11, 5)], (11, 7): [(11, 2), (11, 3), (11, 5)],
    (11, 8): [(11, 5), (11, 6), (11, 7)], (11, 9): [(11, 2), (11, 3), (11, 5), (11, 7)],
    (12, 1): [(1, 5)], (12, 5): [(2, 2), (12, 1), (12, 3), (12, 4)],
    (12, 6): [(1, 5), (2, 2), (12, 1), (12, 2), (12, 5)], (12, 7): [(12, 5)],
    (12, 8): [(5, 4), (12, 1), (12, 3), (12, 5)], (12, 9): [(12, 1), (12, 2), (12, 3), (12, 5)],
}
# Results that a section names only to compare with them or as a reason for a question.
NAMED = {(3, 2): [(2, 9)], (3, 7): [(2, 4)], (5, 2): [(4, 5)], (7, 5): [(6, 4), (6, 5)], (8, 5): [(6, 4)],
         (8, 8): [(6, 2)], (9, 6): [(7, 6)], (9, 7): [(7, 9)], (9, 8): [(5, 3)]}
for uses in (SEC_USES, NAMED):   # every section uses and names only sections before it
    assert all(u < x and x[1] <= SECTIONS[x[0]] and u[1] <= SECTIONS[u[0]] for x, us in uses.items() for u in us)


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


# The sections of a chapter use exactly the chapters that the chapter uses.
for c in SECTIONS:
    assert {u for s in range(1, SECTIONS[c] + 1) for u, _ in sec_uses(c, s)} - {c} \
        == set(USES.get(c, [])), c


def sections(*parts):
    """The sections named by whole chapters, by (chapter, section) pairs and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        c, first, last = (p, 1, SECTIONS[p]) if isinstance(p, int) else (p[0], p[1], p[-1])
        out |= {(c, s) for s in range(first, last + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((1, 1, 5), (2, 1, 4), (12, 1, 7), (12, 9)),
    "D8": sections((1, 1, 5), (2, 1, 4), (2, 6), 4, 5, (9, 1, 7), (12, 1, 5), (12, 8)),
    "D23": sections(3, (6, 1), 8, 9),
    "dense graphs": sections(1, 2, 4, 5, 10, 11),
    "set systems": sections(6, 7, 8, 9),
    "one semester": sections((1, 1, 5), (2, 1, 4), (3, 1, 4), (4, 1, 4), (5, 1, 5), (6, 1, 7), (8, 1, 5), (9, 1),
                             (9, 4, 5), (12, 1, 6)),
}
# The section of the exercise that Section 10.7 uses. The text names it next to the path.
EXERCISE = {"dense graphs": {(6, 7)}}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert missing == EXERCISE.get(name, set()), (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the top row and Part II is
# below its left half. Part IV is the third row, on the right, and Part III is the bottom row.
W, H = 5.0, 1.0
XS = [2.85, 8.75, 14.65, 20.75]
YS = [1.2, 3.8, 6.4, 9.0]
AT = {1: (XS[0], YS[3]), 2: (XS[1], YS[3]), 3: (XS[2], YS[3]), 4: (XS[0], YS[2]), 5: (XS[1], YS[2]),
      11: (XS[1], YS[1]), 12: (XS[2], YS[1]), 10: (XS[3], YS[1]), 8: (XS[0], YS[0]), 6: (XS[1], YS[0]),
      7: (XS[2], YS[0]), 9: (XS[3], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 8.2, 17.5, 10.4), "II": (0.0, 5.6, 11.6, 7.8), "III": (0.0, 0.4, 23.6, 2.6),
         "IV": (5.9, 3.0, 23.6, 5.2)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
TOP = 9.95   # the height of the arrow from 2 to 10 above the box of 3
LEFT = XS[1] - 1.5   # the place where the arrow from 1 comes down to 5
assert BOX[5][0] < LEFT
ROUTE = {(2, 10): [(XS[1], BOX[2][3] + g), (XS[1], TOP), (XS[3], TOP), (XS[3], BOX[10][3] + g)],
         (1, 5): [(XS[0], BOX[1][1] - g), (XS[0], 8.0), (LEFT, 8.0), (LEFT, BOX[5][3] + g)],
         (5, 12): [(BOX[5][2] + g, YS[2]), (XS[2], YS[2]), (XS[2], BOX[12][3] + g)],
         (6, 10): [(XS[1], BOX[6][3] + g), (XS[1], 2.8), (XS[3], 2.8), (XS[3], BOX[10][1] - g)]}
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
       "frames for the four parts. The box of Chapter 12, which has the milestone, is shaded. Part I is the top row, "
       "with 1, 2 and 3 from left to right. Part II is below it on the left, with 4 and 5. Part IV is the third row, "
       "on the right, with 11, 12 and 10 from left to right. Part III is the bottom row, with 8, 6, 7 and 9 from left "
       "to right. Three arrows end at 5: from 4 at its left, from 2 above it, and from 1, which runs right and then "
       "down. Two arrows leave 5: down to 11, and right and then down to 12. Arrows go from 6 left to 8 and right to "
       "7. Two arrows end at 10: one leaves 2 at the top, passes above 3 and comes down, and one leaves 6 at the top, "
       "runs right and goes up. Boxes 3 and 9 have no arrow.")


@figure("d7-front-chapter-graph", size=(FULL, 2.8), alt=ALT)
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
