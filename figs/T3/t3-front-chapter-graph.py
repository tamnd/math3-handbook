"""T3, front matter, fig:t3-chapter-graph. The twelve chapters of T3 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Dirichlet series", 2: "Zeta function", 3: "Prime numbers", 4: "Characters", 5: "Progressions",
          6: "Zero-free regions", 7: "Explicit formula", 8: "Siegel-Walfisz", 9: "Exponential sums",
          10: "Large sieve", 11: "Many moduli", 12: "The hypothesis"}
PARTS = {"I": [1, 2, 3], "II": [4, 5], "III": [6, 7, 8], "IV": [9, 10, 11, 12]}
MILESTONE = {11}   # the chapter that has the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/64_t3.md, Sections 3 and 4.
USES = {2: [1], 3: [1], 4: [1, 2], 5: [1, 3, 4], 6: [2, 4, 5], 7: [1, 2, 3, 4, 5, 6], 8: [1, 2, 4, 5, 6, 7],
        9: [1, 2, 4, 6, 8], 10: [1, 2, 4], 11: [1, 4, 6, 8, 9, 10], 12: [1, 2, 3, 6, 7, 9, 10]}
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
assert ARROWS == [(1, 2), (1, 3), (2, 4), (3, 5), (4, 5), (4, 10), (5, 6), (6, 7), (7, 8), (8, 9), (9, 11), (9, 12),
                  (10, 11), (10, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows
assert {a for a, b in FULL_REACH if b == 11} == set(range(1, 11))   # as the caption says

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it. The last section of each chapter except 6 and 7 is a Link section, and no section names it.
SECTIONS = {1: 10, 2: 10, 3: 10, 4: 10, 5: 10, 6: 9, 7: 9, 8: 10, 9: 10, 10: 10, 11: 10, 12: 10}
SEC_USES = {
    (1, 4): [(1, 1), (1, 3)],
    (1, 6): [(1, 3)], (1, 7): [(1, 2), (1, 4), (1, 5)], (1, 8): [(1, 2), (1, 3), (1, 5)], (1, 9): [(1, 5), (1, 7), (1, 8)],
    (1, 10): [(1, 6), (1, 7)],
    (2, 1): [(1, 5)], (2, 3): [(2, 1), (2, 2), (1, 2)], (2, 4): [(2, 1), (2, 3)], (2, 5): [(2, 1), (2, 3), (2, 4)], (2, 6): [(2, 3), (2, 4)],
    (2, 7): [(2, 3)], (2, 8): [(2, 1), (2, 3), (2, 4), (2, 6)], (2, 9): [(2, 1), (2, 3), (2, 4), (2, 8)], (2, 10): [(2, 2)],
    (3, 2): [(3, 1), (1, 2)], (3, 3): [(3, 2), (1, 3), (1, 4)], (3, 4): [(3, 2), (3, 3), (1, 3)], (3, 5): [(3, 4), (1, 3)],
    (3, 6): [(3, 3), (3, 4), (1, 2), (1, 3), (1, 4), (1, 7)], (3, 7): [(3, 2), (1, 2), (1, 7), (1, 8)], (3, 8): [(3, 2), (3, 4), (1, 8)], (3, 9): [(3, 2), (3, 4)],
    (3, 10): [(3, 5)],
    (4, 1): [(1, 5)], (4, 4): [(4, 2), (4, 3)], (4, 5): [(4, 2), (4, 3), (4, 4), (2, 2)],
    (4, 6): [(4, 2), (4, 3), (4, 5), (1, 2), (1, 3), (1, 5), (2, 3)], (4, 7): [(4, 4), (4, 5), (4, 6), (2, 2), (2, 4)],
    (4, 8): [(4, 6), (4, 7), (2, 4), (2, 5), (2, 6)], (4, 9): [(4, 2), (4, 3), (4, 6), (4, 7), (4, 8), (2, 9)],
    (4, 10): [(4, 2), (4, 5)],
    (5, 1): [(4, 1), (4, 2)], (5, 2): [(5, 1), (4, 2), (4, 6), (1, 5)], (5, 3): [(5, 2), (4, 2), (4, 6)],
    (5, 4): [(5, 2), (5, 3), (4, 4), (4, 5), (4, 6), (1, 2), (1, 4), (1, 6)],
    (5, 5): [(5, 3), (5, 4), (4, 2), (4, 6), (1, 2), (1, 3), (1, 8), (3, 2)],
    (5, 6): [(5, 2), (5, 3), (5, 4), (4, 2), (4, 6), (3, 2), (3, 3), (3, 4)], (5, 7): [(5, 2), (5, 6), (3, 2)],
    (5, 8): [(5, 5), (5, 6), (4, 4)], (5, 9): [(5, 2), (5, 5), (5, 7), (4, 9), (1, 3), (1, 9), (3, 9)],
    (5, 10): [(5, 4), (4, 4)],
    (6, 1): [(2, 1)], (6, 3): [(6, 2), (2, 3), (2, 8)], (6, 4): [(6, 2), (6, 3), (2, 3)],
    (6, 5): [(6, 2), (6, 3), (6, 4), (2, 3), (4, 2), (4, 3), (4, 6), (5, 4)], (6, 6): [(6, 3), (6, 5), (4, 4)],
    (6, 7): [(6, 3), (6, 5), (4, 2), (4, 6), (5, 4)], (6, 8): [(6, 2), (6, 3), (2, 3), (2, 5)],
    (6, 9): [(6, 3), (4, 4), (4, 8), (4, 9), (2, 3)],
    (7, 1): [(2, 6), (3, 2)], (7, 2): [(1, 3)], (7, 3): [(2, 3), (2, 4), (2, 6), (2, 8), (4, 6), (4, 7), (4, 8)],
    (7, 4): [(7, 3), (2, 1), (2, 4), (2, 6), (4, 6), (4, 8)], (7, 5): [(7, 2), (7, 4), (2, 6), (2, 8)],
    (7, 6): [(7, 2), (7, 4), (7, 5), (2, 8), (3, 2), (6, 3), (6, 4)],
    (7, 7): [(7, 2), (7, 4), (7, 5), (4, 3), (4, 8), (5, 4), (6, 5)],
    (7, 8): [(7, 4), (7, 5), (7, 6), (7, 7), (1, 3), (1, 6), (2, 8), (3, 2), (6, 5)], (7, 9): [(7, 3), (7, 5), (2, 3), (2, 9)],
    (8, 1): [(5, 6), (7, 8)], (8, 2): [(4, 2), (6, 5), (6, 6), (7, 4), (7, 6), (7, 7)],
    (8, 3): [(2, 8), (4, 4), (4, 6), (4, 8), (5, 2), (5, 4), (6, 5)], (8, 5): [(8, 2), (8, 3), (6, 7)],
    (8, 6): [(8, 2), (8, 5), (6, 5), (6, 7), (7, 2), (7, 6)], (8, 7): [(8, 3), (8, 4), (4, 4)],
    (8, 8): [(8, 2), (8, 5), (8, 6), (1, 5), (1, 7), (5, 5), (7, 8)], (8, 9): [(8, 6), (8, 7)],
    (8, 10): [(8, 3), (8, 7)],
    (9, 3): [(9, 1), (9, 2)], (9, 4): [(9, 2), (2, 2)],
    (9, 5): [(9, 4), (1, 7), (2, 3), (2, 5), (6, 3), (6, 8)], (9, 6): [(9, 2), (1, 4)],
    (9, 7): [(9, 6), (1, 2), (8, 6)], (9, 8): [(9, 2), (4, 2), (4, 5)], (9, 9): [(9, 6), (9, 7)], (9, 10): [(9, 7)],
    (10, 3): [(10, 1), (10, 2)], (10, 4): [(10, 3), (1, 7)], (10, 5): [(10, 3), (4, 2), (4, 3), (4, 5)],
    (10, 6): [(10, 3), (1, 2), (2, 3)], (10, 7): [(10, 4), (1, 8)], (10, 8): [(10, 5)],
    (10, 9): [(10, 1), (10, 2), (10, 3), (10, 4)], (10, 10): [(10, 2), (10, 4)],
    (11, 2): [(11, 1), (1, 2), (1, 5), (4, 2), (4, 3), (8, 2), (8, 6)], (11, 3): [(11, 2), (4, 5), (9, 6), (10, 8)],
    (11, 4): [(11, 2), (11, 3), (6, 6), (8, 2), (8, 6)],
    (11, 5): [(11, 2), (11, 3), (11, 4), (1, 2), (1, 8), (4, 2), (8, 6), (9, 6), (10, 8)], (11, 6): [(11, 1), (11, 2), (4, 2), (10, 5)],
    (11, 7): [(11, 2), (11, 5), (10, 4)],
    (11, 8): [(11, 1), (11, 5), (11, 6)], (11, 9): [(11, 1), (11, 7)], (11, 10): [(11, 5), (11, 8)],
    (12, 1): [(2, 1), (2, 6), (6, 5), (7, 3)],
    (12, 2): [(1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (3, 2), (3, 6), (6, 2), (7, 2), (7, 8)],
    (12, 3): [(2, 1), (2, 4), (2, 5), (9, 4)], (12, 4): [(2, 3), (7, 3), (10, 6)],
    (12, 5): [(12, 4), (3, 8), (6, 8), (7, 5), (7, 8), (9, 5)],
    (12, 6): [(12, 2), (12, 5), (2, 3), (2, 4), (2, 5), (9, 5), (10, 6)],
    (12, 7): [(12, 4), (2, 3), (2, 4), (2, 6), (7, 3)], (12, 8): [(7, 2), (7, 4), (7, 5), (7, 7), (10, 7)],
    (12, 9): [(12, 7), (12, 8), (2, 3)], (12, 10): [(12, 4)],
}
LINKS = {(c, 10) for c in SECTIONS if c not in (6, 7)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(s == SECTIONS[c] for c, s in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


# The sections of a chapter use exactly the chapters that the chapter uses.
for c in SECTIONS:
    assert {u for s in range(1, SECTIONS[c] + 1) for u, _ in sec_uses(c, s)} - {c} == set(USES.get(c, [])), c


def sections(*parts):
    """The sections named by whole chapters, by (chapter, section) pairs and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        c, first, last = (p, 1, SECTIONS[p]) if isinstance(p, int) else (p[0], p[1], p[-1])
        out |= {(c, s) for s in range(first, last + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
TO_8 = sections((1, 1, 6), (2, 1, 6), (2, 8), (3, 1, 2), (4, 1, 8), (5, 1, 4), (6, 1, 7), (7, 2, 7), (8, 2, 3),
                (8, 5, 6))
MAIN = TO_8 | sections((9, 1, 2), (9, 6), (10, 1, 3), (10, 5), (10, 8), (11, 1, 4))
PATHS = {
    "milestone": MAIN,
    "T9": MAIN | sections((1, 7, 8), (10, 4), (10, 6, 7), (11, 5, 8)),
    "T7": sections((1, 1, 6), (2, 1, 5), (4, 1, 7), (7, 2), (9, 1, 2), (9, 8)),
    "T18": sections((1, 1, 8), (2, 1, 8), (3, 1, 4), (3, 6), (3, 8), (4, 1, 8), (5, 1, 4), (6, 1, 8), (7, 2, 8), (9, 1, 2),
                    (9, 4, 5), (10, 1, 3), (10, 6), (12, 1, 6)),
    "T19": TO_8 | sections((9, 1, 3), (9, 6, 7)),
    "one semester": sections(1, 2, 3, (4, 1, 8), (5, 1, 6), (6, 1, 4), (7, 1, 6)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the top row and Part II the
# row below it. Part III is the column on the right, and Part IV fills the two rows at the bottom.
W, H = 5.0, 1.0
XS = [2.85, 8.7, 14.55, 20.75]
YS = [1.2, 3.1, 6.3, 9.5]
AT = {1: (XS[0], YS[3]), 2: (XS[1], YS[3]), 3: (XS[2], YS[3]), 4: (XS[0], YS[2]), 5: (XS[2], YS[2]),
      6: (XS[3], YS[3]), 7: (XS[3], YS[2]), 8: (XS[3], YS[1]), 9: (XS[2], YS[1]), 10: (XS[0], YS[1]),
      11: (XS[1], YS[1]), 12: (XS[1], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 8.7, 17.4, 10.9), "II": (0.0, 5.5, 17.4, 7.7), "III": (17.9, 2.3, 23.6, 10.9),
         "IV": (0.0, 0.4, 17.4, 4.5)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
GAP_Y = (FRAME["I"][1] + FRAME["II"][3]) / 2   # the height between the frames of Parts I and II
GAP_X = (FRAME["I"][2] + FRAME["III"][0]) / 2  # the line between the frame of Part III and the others
TOP = BOX[2][3] + 0.45   # the height of the line from Chapter 1 over Chapter 2 to Chapter 3
ROUTE = {(1, 3): [(XS[0], BOX[1][3] + g), (XS[0], TOP), (XS[2], TOP), (XS[2], BOX[3][3] + g)],
         (2, 4): [(XS[1], BOX[2][1] - g), (XS[1], GAP_Y), (XS[0], GAP_Y), (XS[0], BOX[4][3] + g)],
         (5, 6): [(BOX[5][2] + g, YS[2]), (GAP_X, YS[2]), (GAP_X, YS[3]), (BOX[6][0] - g, YS[3])],
         (10, 12): [(XS[0], BOX[10][1] - g), (XS[0], YS[0]), (BOX[12][0] - g, YS[0])],
         (9, 12): [(XS[2], BOX[9][1] - g), (XS[2], YS[0]), (BOX[12][2] + g, YS[0])]}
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

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in four labeled frames "
       "for the four parts. The box of Chapter 11, which has the milestone, is shaded. Part I is the top row, with "
       "Chapters 1, 2 and 3 from left to right, an arrow from 1 to 2, and an arrow from 1 over 2 to 3. Part II is the row below it, with "
       "Chapter 4 on the left, Chapter 5 on the right and an arrow from 4 to 5. An arrow goes from 2 down and left to 4, "
       "and one goes from 3 straight down to 5. Part III is a column on the right, with Chapter 6 at the top, 7 below it "
       "and 8 at the bottom, and arrows down from 6 to 7 and from 7 to 8. An arrow goes from 5 right and up to 6. Part IV "
       "fills the bottom left, with Chapters 10, 11 and 9 from left to right and Chapter 12 below 11. Arrows go from 4 "
       "down to 10 and from 8 left to 9. From 10 and from 9 one arrow each goes to 11, between them, and one arrow each "
       "goes down and then across to 12.")


@figure("t3-front-chapter-graph", size=(FULL, 2.9), alt=ALT)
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
