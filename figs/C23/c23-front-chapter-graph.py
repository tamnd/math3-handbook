"""C23, front matter, fig:c23-chapter-graph. The twelve chapters of C23 in their four parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "One species", 2: "Competition", 3: "Structure", 4: "SIR", 5: "Chance", 6: "Networks", 7: "Genes",
          8: "Neurons", 9: "Diffusion", 10: "Patterns", 11: "Chemotaxis", 12: "Waves"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6], "III": [7, 8], "IV": [9, 10, 11, 12]}
MILESTONE = {9, 12}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/105_c23.md, Section 4.
USES = {2: [1], 4: [3], 5: [4], 6: [5], 10: [9], 11: [9], 12: [4, 9]}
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
assert ARROWS == [(1, 2), (3, 4), (4, 5), (4, 12), (5, 6), (9, 10), (9, 11), (9, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that each section uses in a statement or a proof.
SECTIONS = {1: 8, 2: 8, 3: 8, 4: 8, 5: 7, 6: 8, 7: 8, 8: 8, 9: 7, 10: 7, 11: 8, 12: 8}
SEC_USES = {
    (1, 1): [], (1, 2): [], (1, 3): [(1, 2)], (1, 4): [], (1, 5): [], (1, 6): [], (1, 7): [], (1, 8): [],
    (2, 1): [], (2, 2): [(1, 2)], (2, 3): [], (2, 4): [], (2, 5): [], (2, 6): [(2, 5)], (2, 7): [(1, 2)],
    (2, 8): [(2, 5)],
    (3, 1): [], (3, 2): [], (3, 3): [(3, 2)], (3, 4): [(3, 2)], (3, 5): [(3, 2), (3, 3)], (3, 6): [],
    (3, 7): [(3, 3)], (3, 8): [],
    (4, 1): [], (4, 2): [], (4, 3): [(4, 2)], (4, 4): [(4, 3)], (4, 5): [(4, 2)], (4, 6): [(3, 4)], (4, 7): [(4, 2)],
    (4, 8): [(4, 2)],
    (5, 1): [], (5, 2): [], (5, 3): [(5, 2)], (5, 4): [(4, 2), (5, 2)], (5, 5): [(4, 2), (5, 2)], (5, 6): [],
    (5, 7): [],
    (6, 1): [], (6, 2): [], (6, 3): [], (6, 4): [(6, 2), (6, 3)], (6, 5): [(6, 2), (6, 4)],
    (6, 6): [(5, 6), (6, 2), (6, 5)], (6, 7): [], (6, 8): [(6, 2), (6, 4)],
    (7, 1): [], (7, 2): [], (7, 3): [(7, 2)], (7, 4): [(7, 2), (7, 3)], (7, 5): [(7, 2)], (7, 6): [],
    (7, 7): [(7, 5)], (7, 8): [(7, 5)],
    (8, 1): [], (8, 2): [], (8, 3): [], (8, 4): [(8, 3)], (8, 5): [(8, 3)], (8, 6): [(8, 3), (8, 5)], (8, 7): [],
    (8, 8): [(8, 2)],
    (9, 1): [], (9, 2): [], (9, 3): [], (9, 4): [(9, 3)], (9, 5): [(9, 3), (9, 4)], (9, 6): [(9, 3), (9, 4)],
    (9, 7): [(9, 3), (9, 4), (9, 5)],
    (10, 1): [], (10, 2): [], (10, 3): [(10, 2)], (10, 4): [(9, 3), (10, 2)], (10, 5): [(10, 2)], (10, 6): [],
    (10, 7): [(10, 2)],
    (11, 1): [], (11, 2): [(9, 3)], (11, 3): [(11, 2)], (11, 4): [(11, 2), (11, 3)], (11, 5): [(11, 2), (11, 3)],
    (11, 6): [(11, 2), (11, 3)], (11, 7): [(11, 2), (11, 3)], (11, 8): [(9, 3), (11, 2), (11, 3)],
    (12, 1): [], (12, 2): [], (12, 3): [(9, 3), (9, 4), (9, 5)], (12, 4): [(9, 3), (9, 4), (12, 3)],
    (12, 5): [(12, 4)], (12, 6): [(12, 2)], (12, 7): [(12, 2)], (12, 8): [(4, 2)],
}
# The sections that name another section only to compare with it. A reading path need not hold the section that it
# names.
NAMED = {
    (1, 8): [(1, 2)], (2, 3): [(2, 8)], (3, 6): [(3, 2), (3, 3)], (5, 1): [(4, 1)], (5, 6): [(2, 2), (4, 2)],
    (6, 5): [(4, 2)], (6, 7): [(5, 7)], (7, 3): [(3, 3)], (7, 7): [(7, 6)], (8, 7): [(8, 4)], (9, 4): [(2, 2), (4, 2)],
    (9, 6): [(10, 2)], (11, 8): [(10, 2)], (12, 1): [(9, 1)], (12, 6): [(1, 2)], (12, 8): [(4, 3)],
}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(s == 1 for us in SEC_USES.values() for _, s in us)   # no section uses an opening section
assert not any(SEC_USES[c, 1] for c in SECTIONS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)

# The sections of a chapter use the chapters that the chapter uses.
for c in SECTIONS:
    used = {u for s in range(1, SECTIONS[c] + 1) for u, _ in SEC_USES[c, s]} - {c}
    assert used == set(USES.get(c, [])), c


def sections(*ranges):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in ranges for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections(
        (9, 3, 5), (12, 2, 2), (12, 3, 3)),
    "one semester": sections(
        (1, 2, 4), (1, 6, 6), (1, 8, 8), (2, 2, 2), (2, 3, 3), (2, 5, 7), (3, 2, 5), (4, 2, 2), (4, 5, 5), (4, 6, 6),
        (4, 8, 8), (5, 2, 2), (5, 4, 4), (5, 6, 6), (7, 2, 2), (7, 3, 3), (7, 5, 5), (7, 6, 6), (9, 3, 5),
        (10, 2, 2), (10, 3, 3), (12, 2, 2), (12, 3, 3)),
    "no probability": sections(
        (1, 2, 7), (2, 2, 8), (3, 2, 5), (3, 7, 7), (4, 2, 2), (4, 5, 7), (7, 2, 4), (8, 2, 7), (10, 2, 2),
        (10, 3, 3), (12, 2, 2), (12, 6, 8)),
    "epidemics": sections(
        (3, 2, 4), (4, 2, 8), (5, 2, 7), (6, 2, 8), (12, 8, 8)),
    "ecology": sections(
        (1, 2, 8), (2, 2, 8), (3, 2, 8), (9, 2, 7)),
    "genes": sections(
        (7, 2, 8), (9, 3, 5), (12, 2, 5)),
    "neurons": sections(
        (8, 2, 8)),
    "patterns": sections(
        (9, 2, 7), (10, 2, 7), (11, 2, 8), (12, 2, 7)),
}
for name, path in PATHS.items():
    missing = set().union(*(SEC_USES[x] for x in path)) - path
    assert not missing, (name, missing)
    assert path <= set(SEC_USES) and all(s > 1 for _, s in path), name
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. There are five columns and four rows.
W, H = 4.0, 1.0
XS = [2.25, 6.9, 12.3, 16.95, 21.6]
YS = [0.7, 2.55, 5.65, 8.55]
AT = {1: (XS[0], YS[3]), 2: (XS[1], YS[3]), 3: (XS[1], YS[2]), 4: (XS[2], YS[2]), 5: (XS[3], YS[2]),
      6: (XS[4], YS[2]), 7: (XS[3], YS[3]), 8: (XS[4], YS[3]), 9: (XS[3], YS[1]), 10: (XS[4], YS[1]),
      11: (XS[3], YS[0]), 12: (XS[2], YS[1])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 4.95, 9.15, 9.75), "II": (10.05, 4.95, 23.85, 6.85), "III": (14.7, 7.85, 23.85, 9.75),
         "IV": (10.05, -0.05, 23.85, 3.75)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
ROUTE = {}
for a, b in ARROWS:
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
       "frames for the four parts. The boxes of Chapters 9 and 12, which have the shortest path to the milestone, are "
       "shaded. The frame of Part I is on the left, with Chapters 1 and 2 in its upper row and Chapter 3 below 2. "
       "Part II is on the right of Chapter 3, with Chapters 4, 5 and 6 in a row. Part III is above Part II, with "
       "Chapters 7 and 8. Part IV is below Part II, with Chapters 12, 9 and 10 in its upper row and Chapter 11 below "
       "9. Arrows go right from 1 to 2, 3 to 4, 4 to 5, 5 to 6 and 9 to 10. An arrow goes left from 9 to 12, and "
       "arrows go down from 4 to 12 and from 9 to 11. No arrow meets Chapter 7 or Chapter 8.")


@figure("c23-front-chapter-graph", size=(FULL, 2.55), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        # The arrow from 4 to 12 comes in at the top of the frame of Part IV, so its name stands at the bottom.
        c.text((x0 + 0.2, y0 + 0.75 if p == "IV" else y1 - 0.34), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        core = n in MILESTONE
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else "white")
        c.text(AT[n], f"{n} {TITLES[n]}", size="footnotesize")
    for a, b in ARROWS:
        c.arrow(*ROUTE[a, b], width=0.6)
