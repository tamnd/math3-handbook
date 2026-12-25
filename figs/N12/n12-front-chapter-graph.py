"""N12, front matter, fig:n12-chapter-graph. The twelve chapters of N12 in their five parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the uses from the
list of chapter uses below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Domains", 2: "Adjoints", 3: "Bounded", 4: "Unbounded", 5: "Stone", 6: "Forms", 7: "Perturbing",
          8: "Essential", 9: "Min-max", 10: "Hydrogen", 11: "Traces", 12: "Scattering"}
PARTS = {"I": [1, 2], "II": [3, 4, 5], "III": [6, 7], "IV": [8, 9], "V": [10, 11, 12]}
MILESTONE = {1, 2, 3, 4, 5}   # the chapters that hold the proof of the milestone
# The chapters that each chapter uses: the chapters whose labels the sections of the chapter cite, as written.
USES = {2: [1], 3: [1], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [1, 2, 4, 5], 7: [1, 2, 4, 5, 6], 8: [1, 2, 4, 5, 6, 7],
        9: [2, 4, 6, 7, 8], 10: [1, 4, 5, 7, 8, 9], 11: [4, 6, 8, 9], 12: [3, 4, 5, 7]}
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
assert ARROWS == [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (7, 12), (8, 9), (9, 10), (9, 11)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses: the earlier sections whose labels it cites, and
# the earlier sections of its own chapter that it builds on. A section that the list does not name uses the section
# before it, and the first section of a chapter that the list does not name uses nothing. The sections 2.9, 6.9, 9.8,
# 10.10 and 11.10 are the Link sections, and no section names them.
SECTIONS = {1: 8, 2: 9, 3: 8, 4: 8, 5: 8, 6: 9, 7: 9, 8: 9, 9: 8, 10: 10, 11: 10, 12: 8}
SEC_USES = {
    (1, 5): [(1, 2), (1, 3), (1, 4)], (1, 7): [(1, 2), (1, 4), (1, 5), (1, 6)], (1, 8): [(1, 5)],
    (2, 1): [(1, 2), (1, 3), (1, 5)], (2, 2): [(2, 1), (1, 2), (1, 4)], (2, 3): [(2, 1), (2, 2), (1, 5)],
    (2, 4): [(2, 2), (2, 3), (1, 4), (1, 6)], (2, 5): [(2, 2), (2, 3), (2, 4)],
    (2, 6): [(2, 1), (2, 2), (2, 4), (2, 5)], (2, 8): [(2, 2), (2, 3), (2, 6), (2, 7)],
    (2, 9): [(2, 3), (2, 6), (2, 8)],
    (3, 1): [(1, 6)], (3, 4): [(3, 2), (3, 3)], (3, 5): [(3, 1), (3, 2), (3, 4), (1, 6)],
    (3, 6): [(3, 3), (3, 4), (3, 5)], (3, 7): [(3, 2), (3, 3), (3, 4), (3, 5)], (3, 8): [(3, 1), (3, 4), (3, 5)],
    (4, 1): [(1, 6), (2, 4), (3, 3)], (4, 2): [(4, 1), (3, 3)],
    (4, 3): [(4, 2), (2, 3), (2, 5), (3, 2), (3, 3), (3, 4), (3, 7)],
    (4, 4): [(4, 1), (4, 2), (4, 3), (1, 6), (2, 2), (2, 4), (3, 2), (3, 4), (3, 5), (3, 6)],
    (4, 5): [(4, 2), (4, 3), (4, 4), (3, 2), (3, 3), (3, 4), (3, 5)], (4, 6): [(4, 3), (4, 4), (2, 4)],
    (4, 7): [(4, 2), (4, 3), (4, 4), (4, 5), (4, 6), (2, 3), (2, 4)], (4, 8): [(4, 6), (4, 7)],
    (5, 1): [(4, 6)], (5, 2): [(5, 1), (1, 6), (3, 2), (4, 2), (4, 3), (4, 4), (4, 6)],
    (5, 3): [(5, 1), (5, 2), (4, 2), (4, 4), (4, 7)], (5, 4): [(5, 3), (2, 3)],
    (5, 5): [(5, 3), (5, 4), (1, 4), (2, 3), (4, 7)], (5, 6): [(5, 1), (5, 3), (2, 2), (3, 6), (4, 2), (4, 6)],
    (5, 7): [(5, 3), (2, 2)], (5, 8): [(5, 1), (5, 6), (5, 7), (2, 2), (4, 8)],
    (6, 2): [(6, 1), (4, 2), (4, 4)], (6, 3): [(6, 2), (2, 3), (2, 4), (4, 2), (4, 4)],
    (6, 4): [(6, 2), (6, 3), (2, 3), (2, 4), (2, 6)],
    (6, 5): [(6, 1), (6, 2), (6, 3), (6, 4), (2, 3), (2, 4), (4, 6), (4, 7)],
    (6, 6): [(6, 2), (6, 3), (6, 5), (1, 3), (4, 6), (4, 7), (5, 2)],
    (6, 7): [(6, 3), (6, 4), (1, 2), (2, 2), (2, 6)], (6, 8): [(6, 3), (6, 5), (6, 6)],
    (6, 9): [(6, 1), (6, 5), (6, 6), (6, 7)],
    (7, 1): [(2, 2), (4, 3)], (7, 2): [(7, 1), (1, 4), (2, 3), (2, 4)],
    (7, 3): [(7, 1), (7, 2), (1, 4), (2, 3), (2, 4), (4, 2), (5, 2)], (7, 4): [(7, 3), (1, 4), (4, 6), (6, 3)],
    (7, 5): [(7, 3), (1, 5), (4, 2), (4, 4)], (7, 6): [(7, 2), (7, 3), (7, 5), (4, 7)], (7, 7): [(7, 6), (2, 4)],
    (7, 8): [(7, 5), (1, 4), (2, 3), (4, 2), (4, 4), (5, 4), (6, 5)], (7, 9): [(7, 7), (2, 4)],
    (8, 1): [(2, 2), (4, 6), (5, 6)], (8, 2): [(2, 4), (4, 3), (4, 4), (4, 7)], (8, 3): [(8, 2), (4, 2), (4, 4)],
    (8, 4): [(8, 2), (8, 3)], (8, 5): [(8, 1), (8, 2), (8, 4), (7, 3)],
    (8, 6): [(8, 4), (2, 3), (2, 4), (6, 3), (6, 5), (7, 7)], (8, 7): [(8, 2), (8, 4), (1, 3)],
    (8, 8): [(8, 2), (8, 3), (6, 3), (7, 4)], (8, 9): [(8, 1), (8, 5), (8, 8)],
    (9, 1): [(6, 2), (6, 3), (7, 9), (8, 5), (8, 6)],
    (9, 2): [(9, 1), (4, 2), (4, 4), (6, 2), (6, 3), (6, 5), (8, 2)], (9, 3): [(9, 2), (6, 5), (8, 2)],
    (9, 4): [(9, 2), (9, 3), (6, 5)], (9, 5): [(9, 1), (9, 2), (9, 3), (2, 4), (4, 2), (6, 2), (7, 9)],
    (9, 6): [(9, 2), (9, 3), (6, 3), (7, 4), (8, 5)], (9, 7): [(9, 3), (9, 5), (2, 4), (6, 3), (6, 8), (7, 9)],
    (9, 8): [(9, 2), (9, 3), (9, 4), (9, 5)],
    (10, 1): [(8, 5), (9, 6)], (10, 2): [(10, 1), (4, 6)], (10, 4): [(10, 2), (1, 1), (4, 6)],
    (10, 5): [(10, 2), (10, 4)], (10, 6): [(10, 5), (5, 5), (7, 3), (8, 5), (9, 6)],
    (10, 7): [(10, 6), (5, 5), (7, 3), (7, 4)], (10, 8): [(10, 6), (5, 5), (7, 3)],
    (10, 9): [(10, 2), (10, 6), (8, 9)], (10, 10): [(10, 5), (10, 6)],
    (11, 1): [(6, 5)], (11, 5): [(11, 4), (8, 5), (9, 3)], (11, 6): [(11, 3), (4, 7), (6, 6), (8, 4)],
    (11, 7): [(11, 6), (9, 3)], (11, 9): [(11, 1), (11, 6), (11, 7)], (11, 10): [(11, 6), (11, 7), (11, 9)],
    (12, 1): [(5, 6)], (12, 2): [(12, 1), (3, 6), (5, 3), (5, 4), (7, 3)], (12, 3): [(12, 2), (5, 4), (7, 3)],
    (12, 4): [(12, 1), (12, 2), (12, 3), (3, 6), (5, 6)], (12, 5): [(12, 2), (4, 4)],
    (12, 6): [(12, 5), (4, 6), (7, 3), (7, 4)], (12, 8): [(12, 6), (12, 7), (5, 8)],
}
LINKS = {(2, 9), (6, 9), (9, 8), (10, 10), (11, 10)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(s == SECTIONS[c] for c, s in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(1 <= s <= SECTIONS[c] for x, us in SEC_USES.items() for c, s in [x, *us])


def chapter(c):
    """The sections of a whole chapter in a reading path: all but its Link section, as the front matter says."""
    return {(c, s) for s in range(1, SECTIONS[c] + 1)} - LINKS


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


# The reading paths of the front matter contain every section that their sections use. A later result that a section
# quotes ahead of time, as the example of the sech well in Section 5.6 quotes Sections 12.4 and 12.6, is not a use.
PATHS = {
    "milestone": sections(1, (2, 1, 5), (3, 1, 7), 4, (5, 1, 4)),
    "C14": sections(1, 2, 3, 4, 5, (6, 1, 5), 7, 8, (9, 1, 3), (9, 6, 6), 10, 12),
    "N14": sections(1, 2, 3, (4, 1, 7), (5, 1, 4)),
    "N47": sections(1, 2, 3, 4, 5, (6, 1, 5), 7, 8, (9, 1, 3), (11, 1, 5)),
    "T11": sections(1, 2, 3, 4, (5, 1, 3), (5, 6, 6), (6, 1, 7), (7, 1, 7), (7, 9, 9), (8, 1, 6), (9, 1, 4),
                    (11, 1, 3), (11, 6, 7)),
    "C10 and N32": sections(1, (2, 1, 6), (3, 1, 7), 4, (5, 1, 3), (5, 6, 6), 6, (7, 1, 7), (7, 9, 9), (8, 1, 6),
                            (9, 1, 5), (9, 7, 7)),
    "one semester": sections(1, 2, 3, 4, 5, 6, (7, 1, 4), (8, 1, 5)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)
assert {c for c, _ in PATHS["milestone"]} == MILESTONE   # the shaded chapters are those of the milestone path

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. The boxes stand in five columns and
# three rows, and the chapters snake through them. The bottom row holds Parts I and II, with Chapters 1 to 5 from left
# to right. The middle row holds Parts IV and III, with Chapters 6 to 9 from right to left, so that 6 stands above 5.
# The top row holds Part V, with Chapter 10 above the empty place at the left of 9, 11 above 9 and 12 above 8. The
# arrow from 1 to 3 runs below the bottom row and the arrow from 2 to 4 above it, so that they pass the box between.
# The arrow from 7 to 12 runs up through the gap between the middle and the top frames, and the arrow from 9 to 10
# leaves 9 to the left and turns up.
W, H = 3.8, 1.0
XS = [2.15, 6.95, 11.75, 16.55, 21.35]
YS = [0.8, 3.9, 6.7]
AT = {1: (XS[0], YS[0]), 2: (XS[1], YS[0]), 3: (XS[2], YS[0]), 4: (XS[3], YS[0]), 5: (XS[4], YS[0]),
      6: (XS[4], YS[1]), 7: (XS[3], YS[1]), 8: (XS[2], YS[1]), 9: (XS[1], YS[1]),
      10: (XS[0], YS[2]), 11: (XS[1], YS[2]), 12: (XS[2], YS[2])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.6, 9.1, 2.6), "II": (9.6, -0.6, 23.5, 2.6), "IV": (4.2, 3.0, 13.9, 5.4),
         "III": (14.4, 3.0, 23.5, 5.4), "V": (0.0, 5.8, 13.9, 8.2)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters, and no other box
    f = FRAME[p]
    inside = {n for n, b in BOX.items() if f[0] < b[0] and b[2] < f[2] and f[1] < b[1] and b[3] < f[3]}
    assert inside == set(chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
LOW, HIGH, GAP = -0.25, 1.75, 5.6   # the heights of the detours below and above the bottom row, and between frames
ROUTE = {(1, 3): [(AT[1][0], BOX[1][1] - g), (AT[1][0], LOW), (AT[3][0], LOW), (AT[3][0], BOX[3][1] - g)],
         (2, 4): [(AT[2][0], BOX[2][3] + g), (AT[2][0], HIGH), (AT[4][0], HIGH), (AT[4][0], BOX[4][3] + g)],
         (7, 12): [(BOX[7][2] - 0.85, BOX[7][3] + g), (BOX[7][2] - 0.85, GAP), (BOX[12][2] - 1.05, GAP),
                   (BOX[12][2] - 1.05, BOX[12][1] - g)],
         (9, 10): [(BOX[9][0] - g, AT[9][1]), (AT[10][0], AT[9][1]), (AT[10][0], BOX[10][1] - g)]}
assert FRAME["I"][1] < LOW < BOX[1][1] and BOX[3][3] < HIGH < FRAME["II"][3] - 0.6
assert FRAME["III"][3] < GAP < FRAME["V"][1]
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

# A strut gives every box label the same height and depth, so that letters below the line (as in "Adjoints") do not
# move a label up.
STRUT = r"\strut"

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in five labeled frames "
       "for the five parts. The boxes of Chapters 1 to 5, which hold the proof of the milestone, are shaded. The boxes "
       "stand in three rows. The bottom row holds Part I with Chapters 1 and 2 and Part II with Chapters 3, 4 and 5. "
       "Arrows run to the right from 1 to 2, from 3 to 4 and from 4 to 5. There is no arrow from 2 to 3. An arrow "
       "leaves 1 downward, runs below 2 and comes up into 3, and an arrow leaves 2 upward, runs above 3 and comes down "
       "into 4. An arrow runs up from 5 to Chapter 6 at the right end of the middle row. The middle row holds Part IV "
       "on the left, with Chapters 9 and 8, and Part III on the right, with Chapters 7 and 6, and arrows run to the "
       "left from 6 to 7, from 7 to 8 and from 8 to 9. The top row holds Part V on the left, with Chapters 10, 11 and "
       "12. An arrow leaves the top of 7, runs to the left between the frames and goes up into 12. An arrow runs "
       "straight up from 9 to 11, and an arrow leaves 9 to the left and turns up to 10.")


@figure("n12-front-chapter-graph", size=(FULL, 2.65), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.4), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        core = n in MILESTONE
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else "white")
        c.text(AT[n], f"{n} {TITLES[n]}" + STRUT)
    for a, b in ARROWS:
        pts = ROUTE[a, b]
        if len(pts) == 2:
            c.arrow(*pts, width=0.6)
        else:
            c.polyline(pts, width=0.6, arrow="->")
