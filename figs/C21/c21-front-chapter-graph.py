"""C21, front matter, fig:c21-chapter-graph. The twelve chapters of C21 in their three parts, and the arrows between
the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of section prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use, except
the four uses that serve one remark or one result. Last it checks the drawing: no arrow runs through a box, and no two
arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Strategic games", 2: "Zero-sum games", 3: "Fixed points", 4: "Computation", 5: "Extensive games",
          6: "Bayesian games", 7: "Repeated games", 8: "Correlation", 9: "Cooperation", 10: "Social choice",
          11: "Evolution", 12: "Arrow-Debreu"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6, 7, 8], "III": [9, 10, 11, 12]}
MILESTONE = {3, 12}   # the chapters with sections on the shortest path to the milestone
# The chapters that each chapter uses, from docs/plan/104_c21.md, Section 4.
USES = {3: [1], 4: [1], 5: [1, 2, 3], 6: [1, 3, 5], 7: [1, 2, 5], 8: [1, 2], 9: [3], 11: [1], 12: [3]}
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
assert ARROWS == [(1, 3), (1, 4), (1, 8), (1, 11), (2, 5), (2, 8), (3, 5), (3, 9), (3, 12), (5, 6), (5, 7)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that each section uses in a statement or a proof.
SECTIONS = {c: 9 for c in TITLES}
SECTIONS[2] = 8
SEC_USES = {(c, s): [] for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
SEC_USES.update({
    (1, 3): [(1, 2)], (1, 4): [(1, 2), (1, 3)], (1, 5): [(1, 4)], (1, 6): [(1, 4)], (1, 7): [(1, 4)],
    (1, 8): [(1, 3)],
    (2, 3): [(2, 2)], (2, 4): [(2, 3)], (2, 5): [(2, 2)], (2, 6): [(2, 2), (2, 3)], (2, 7): [(2, 2), (2, 3)],
    (3, 3): [(3, 2)], (3, 4): [(1, 4), (3, 3)], (3, 5): [(1, 2)], (3, 6): [(3, 3), (3, 5)], (3, 7): [(3, 5), (3, 6)],
    (3, 8): [(3, 2), (3, 3)],
    (4, 2): [(1, 4)], (4, 3): [(1, 4), (4, 2)], (4, 4): [(4, 3)], (4, 6): [(4, 4)], (4, 7): [(1, 4)],
    (5, 2): [(1, 2)], (5, 3): [(5, 2)], (5, 4): [(1, 2), (5, 2)], (5, 5): [(2, 2), (5, 4)], (5, 6): [(5, 3)],
    (5, 7): [(1, 3), (1, 4), (3, 7)],
    (6, 2): [(1, 4), (3, 4)], (6, 4): [(6, 2)], (6, 5): [(6, 2)], (6, 6): [(6, 2)], (6, 7): [(1, 3), (6, 2)],
    (6, 8): [(5, 4), (6, 2)],
    (7, 2): [(1, 2), (5, 2)], (7, 3): [(5, 3), (7, 2)], (7, 4): [(5, 3), (7, 2)], (7, 5): [(7, 4)],
    (7, 6): [(7, 4), (7, 5)], (7, 7): [(7, 4)], (7, 8): [(2, 3), (2, 7)],
    (8, 2): [(1, 4)], (8, 3): [(2, 3), (8, 2)], (8, 5): [(2, 2), (8, 2), (8, 4)], (8, 6): [(8, 2), (8, 3), (8, 5)],
    (8, 7): [(2, 3), (8, 4)],
    (9, 3): [(9, 2)], (9, 4): [(9, 2), (9, 3)], (9, 5): [(9, 2)], (9, 7): [(9, 2)], (9, 8): [(3, 2)],
    (10, 5): [(10, 3)], (10, 6): [(10, 4)],
    (11, 2): [(1, 4)], (11, 4): [(1, 4), (11, 3)], (11, 5): [(11, 2), (11, 4)], (11, 6): [(11, 3)],
    (11, 7): [(11, 3)], (11, 8): [(11, 3)],
    (12, 3): [(3, 5), (12, 2)], (12, 4): [(3, 6)], (12, 5): [(12, 3), (12, 4)], (12, 6): [(3, 5), (3, 6), (12, 5)],
    (12, 7): [(12, 3)], (12, 8): [(12, 3)],
})
# The uses that serve one remark or one result only (the plan, Section 4). A reading path may skip them.
PARTIAL = {(3, 5): [(1, 2)], (6, 2): [(3, 4)], (7, 8): [(2, 7)], (9, 4): [(9, 3)]}
# The sections that name another section only to compare with it. A reading path need not hold the section that it
# names.
NAMED = {(8, 5): [(2, 3), (2, 8)], (9, 6): [(5, 6)], (12, 9): [(4, 6)]}
assert set(SEC_USES) == {(c, s) for c in SECTIONS for s in range(1, SECTIONS[c] + 1)}
assert not any(s == 1 for us in SEC_USES.values() for _, s in us)   # no section uses an opening section
assert not any(SEC_USES[c, 1] for c in SECTIONS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(u in SEC_USES and u not in SEC_USES[x] for x, us in NAMED.items() for u in us)
assert all(set(us) <= set(SEC_USES[x]) for x, us in PARTIAL.items())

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
        (3, 2, 3), (3, 5, 6), (12, 2, 5)),
    "existence": sections(
        (1, 2, 4), (3, 2, 4)),
    "zero-sum games and learning": sections(
        (1, 2, 4), (2, 2, 8), (8, 2, 2), (8, 4, 5)),
    "algorithmic game theory": sections(
        (1, 2, 6), (2, 2, 3), (3, 2, 3), (3, 8, 8), (4, 2, 9), (8, 2, 6)),
    "economics": sections(
        (1, 2, 9), (2, 2, 3), (3, 2, 7), (5, 2, 9), (6, 2, 9), (7, 2, 9), (12, 2, 9)),
    "social choice and fair division": sections(
        (1, 2, 4), (3, 2, 2), (9, 2, 8), (10, 2, 9)),
    "biology": sections(
        (1, 2, 9), (11, 2, 9)),
    "one semester": sections(
        (1, 2, 9), (2, 2, 5), (2, 8, 8), (3, 2, 7), (3, 9, 9), (5, 2, 4), (5, 6, 6), (6, 2, 5), (9, 2, 2), (9, 4, 4),
        (9, 6, 6), (10, 2, 2), (10, 4, 4)),
}
for name, path in PATHS.items():
    need = set().union(*(set(SEC_USES[x]) - set(PARTIAL.get(x, [])) for x in path))
    missing = need - path
    assert not missing, (name, missing)
    assert path <= set(SEC_USES) and all(s > 1 for _, s in path), name
    assert name == "milestone" or {(1, 2), (1, 4)} <= path, name   # every other path starts with 1.2 and 1.4
assert {c for c, _ in PATHS["milestone"]} == MILESTONE

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the middle row, Part II is
# above its right half and Part III below it.
W, H = 4.2, 1.0
XS = [2.25, 7.15, 12.05, 16.95, 21.85]
YB, YM, YT1, YT2 = 2.55, 5.65, 8.6, 10.4
AT = {2: (XS[0], YM), 4: (XS[1], YM), 1: (XS[2], YM), 3: (XS[3], YM),
      8: (XS[2], YT1), 5: (XS[3], YT1), 6: (XS[4], YT1), 7: (XS[3], YT2),
      10: (XS[1], YB), 11: (XS[2], YB), 9: (XS[3], YB), 12: (XS[4], YB)}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (-0.05, 4.95, 19.25, 7.05), "II": (9.75, 7.85, 24.15, 11.75), "III": (4.85, 1.6, 24.15, 3.9)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
YMID = 7.45                     # the arrow from 2 to 8 runs between the frames of Parts I and II
YTOP = 12.15                    # the arrow from 2 to 5 runs above the frame of Part II
XGAP = (XS[2] + XS[3]) / 2      # and comes down between Chapters 8 and 5
ROUTE = {
    (2, 8): [(XS[0] + 1.2, YM + H / 2 + g), (XS[0] + 1.2, YMID), (XS[2] - 1.0, YMID), (XS[2] - 1.0, YT1 - H / 2 - g)],
    (2, 5): [(XS[0], YM + H / 2 + g), (XS[0], YTOP), (XGAP, YTOP), (XGAP, YT1), (XS[3] - W / 2 - g, YT1)],
    (3, 12): [(XS[3] + W / 2 + g, YM), (XS[4], YM), (XS[4], YB + H / 2 + g)],
}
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

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in three labeled "
       "frames for the three parts. The boxes of Chapters 3 and 12, which hold the shortest path to the milestone, "
       "are shaded. The frame of Part I is a row with Chapters 2, 4, 1 and 3 from left to right. Part II is above the "
       "right half of this row, with Chapters 8, 5 and 6 in a row and Chapter 7 above 5. Part III is below it, with "
       "Chapters 10, 11, 9 and 12 in a row. From Chapter 1 arrows go left to 4, right to 3, up to 8 and down to 11. "
       "From Chapter 3 arrows go up to 5, down to 9, and right and then down to 12. From Chapter 5 arrows go right "
       "to 6 and up to 7. From Chapter 2 one arrow goes up and right to 8, and a long arrow goes up above Part II and "
       "comes down to 5. Chapter 10 has no arrow.")


@figure("c21-front-chapter-graph", size=(FULL, 2.75), alt=ALT)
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
