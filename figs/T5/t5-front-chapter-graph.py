"""T5, front matter, fig:t5-chapter-graph. The twelve chapters of T5 in their five parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. Two paths
read Chapter 11 over the p-adic numbers only, and QP has the shorter uses for them. Last it checks the drawing: no
arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Absolute values", 2: "Completions", 3: "Hensel's lemma", 4: "Complete rings", 5: "Extensions",
          6: "Unramified, tame", 7: "Ramification", 8: "The different", 9: "Witt vectors", 10: "Characteristic p",
          11: "Hilbert symbol", 12: "Hasse-Minkowski"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6], "III": [7, 8], "IV": [9, 10], "V": [11, 12]}
MILESTONE = {12}   # the chapter that has the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/68_t5.md, Sections 3 and 4.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2, 3, 4], 6: [2, 3, 4, 5], 7: [2, 4, 5, 6], 8: [3, 5, 6, 7],
        9: [2, 4, 5, 6], 10: [1, 2, 3, 5, 6, 7, 8], 11: [3, 4, 5, 6, 7], 12: [1, 3, 11]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (6, 9), (7, 8), (7, 11), (8, 10), (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it. The last section of Chapters 2 and 12 is a Link section, and no section names it.
SECTIONS = {1: 9, 2: 10, 3: 8, 4: 9, 5: 9, 6: 9, 7: 9, 8: 8, 9: 9, 10: 9, 11: 9, 12: 10}
SEC_USES = {
    (1, 5): [(1, 2)], (1, 6): [(1, 1), (1, 4), (1, 2)], (1, 7): [(1, 4)], (1, 8): [(1, 2)], (1, 9): [(1, 5), (1, 6)],
    (2, 2): [(1, 2), (1, 4)], (2, 5): [(2, 4), (1, 6)], (2, 6): [(2, 4), (1, 3)], (2, 7): [(2, 6)],
    (2, 8): [(2, 5), (2, 6), (1, 6), (2, 2)], (2, 9): [(2, 4), (2, 7)], (2, 10): [(2, 6), (2, 7)],
    (3, 2): [(2, 4), (1, 7)], (3, 4): [(2, 4), (2, 6)], (3, 5): [(3, 1), (3, 2), (3, 4)],
    (3, 6): [(3, 4), (3, 5), (2, 6)], (3, 7): [(3, 2), (3, 4)], (3, 8): [(3, 2), (3, 5)],
    (4, 2): [(2, 4)], (4, 3): [(2, 4), (3, 4)], (4, 4): [(4, 3), (2, 5), (3, 4)], (4, 5): [(4, 1), (2, 7)],
    (4, 6): [(4, 5), (2, 3)], (4, 7): [(4, 5), (4, 6), (3, 4), (4, 2)], (4, 8): [(4, 5), (4, 7), (2, 7), (3, 4)],
    (4, 9): [(4, 2), (4, 3), (4, 4), (4, 6), (1, 2), (2, 6)],
    (5, 2): [(2, 2)], (5, 3): [(5, 1), (5, 2), (3, 3), (1, 2)], (5, 4): [(5, 3), (4, 2), (2, 4), (2, 8)],
    (5, 5): [(5, 3), (1, 7)], (5, 6): [(5, 3)], (5, 7): [(5, 3), (5, 4), (3, 1), (2, 2), (1, 8)],
    (5, 9): [(5, 3), (5, 5), (2, 2), (2, 3), (3, 4)],
    (6, 2): [(5, 4), (4, 2), (3, 4)], (6, 3): [(6, 2), (3, 4), (4, 5)], (6, 4): [(6, 2), (6, 3), (5, 4)],
    (6, 5): [(6, 1), (5, 4)], (6, 6): [(6, 4), (6, 5), (3, 4)],
    (6, 7): [(6, 1), (6, 4), (6, 5), (6, 6), (5, 6), (4, 8), (2, 6)], (6, 8): [(6, 3), (6, 5), (3, 4)],
    (6, 9): [(6, 2), (6, 5), (6, 7)],
    (7, 1): [(6, 8)], (7, 2): [(6, 4), (6, 5), (5, 4), (4, 2)], (7, 3): [(7, 1), (7, 2), (5, 3)],
    (7, 4): [(7, 3), (6, 6), (4, 5)], (7, 5): [(7, 3), (7, 2)], (7, 6): [(7, 4), (7, 5)], (7, 7): [(7, 6), (6, 8)],
    (7, 8): [(7, 4), (6, 3), (4, 5), (2, 7)], (7, 9): [(7, 3), (5, 5), (6, 5)],
    (8, 1): [(5, 7)], (8, 2): [(5, 4)], (8, 3): [(8, 2), (7, 2), (6, 2)], (8, 4): [(8, 3), (7, 3), (7, 6)],
    (8, 5): [(8, 3), (8, 4), (6, 5), (6, 6)], (8, 6): [(8, 1), (8, 2), (5, 7)],
    (8, 7): [(8, 5), (8, 6), (6, 8), (3, 4)], (8, 8): [(8, 5), (8, 6), (5, 7)],
    (9, 1): [(4, 3)], (9, 5): [(9, 4), (4, 3), (6, 3), (2, 4)], (9, 6): [(9, 5), (6, 5), (5, 4), (4, 2)],
    (9, 7): [(9, 2), (9, 5)], (9, 8): [(9, 4)], (9, 9): [(9, 5), (5, 9)],
    (10, 1): [(1, 6)], (10, 2): [(10, 1), (1, 6), (2, 8), (5, 7), (6, 5)], (10, 3): [(2, 5), (6, 5), (7, 3), (8, 4)],
    (10, 4): [(10, 1)], (10, 5): [(10, 2), (10, 4)], (10, 6): [(10, 2), (6, 5), (5, 7), (6, 2), (8, 3)],
    (10, 7): [(2, 5), (3, 6)], (10, 9): [(10, 3), (10, 5)],
    (11, 1): [(3, 4)], (11, 3): [(11, 2), (3, 4)], (11, 4): [(11, 1), (11, 2), (4, 8), (5, 3), (6, 3), (7, 8)],
    (11, 5): [(11, 3), (11, 4), (4, 8), (6, 3)],
    (11, 6): [(11, 2), (11, 4), (11, 5)], (11, 7): [(11, 3), (11, 5), (11, 6), (4, 8)],
    (11, 8): [(6, 3), (11, 4), (11, 7)],
    (11, 9): [(11, 5), (11, 7), (3, 4)],
    (12, 1): [(11, 1)], (12, 2): [(12, 1), (11, 5)], (12, 3): [(12, 2), (11, 4), (1, 5), (3, 4), (11, 5)],
    (12, 4): [(12, 3), (11, 7), (1, 5), (3, 4), (11, 2), (11, 3)], (12, 5): [(12, 3), (12, 4), (11, 7), (11, 2)],
    (12, 7): [(12, 4), (3, 4)], (12, 8): [(12, 5), (11, 3)], (12, 9): [(12, 4), (11, 9)], (12, 10): [(12, 7)],
}
# Over the p-adic numbers Chapter 11 needs less: the squares are known from T2, and the direct proof of Section 11.5
# replaces the index of the norm group.
QP = {(11, 4): [(11, 1), (11, 2)], (11, 5): [(11, 3), (11, 4)],
      (11, 7): [(11, 3), (11, 5), (11, 6)]}
LINKS = {(2, 10), (12, 10)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names a Link section
assert all(s == SECTIONS[c] for c, s in LINKS)
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every section uses only sections before it
assert all(set(us) <= set(SEC_USES[x]) for x, us in QP.items())   # the short uses are part of the full ones


def sec_uses(c, s, short=False):
    if short and (c, s) in QP:
        return set(QP[c, s])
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
PATHS = {
    "milestone": sections((1, 1, 5), (2, 1, 4), (2, 6), (3, 4), (11, 1, 7), (12, 1, 6)),
    "T6": sections(1, 2, 3, 4, 5, 6, 7, 8, (9, 1, 4), (9, 8), (10, 1, 3), (11, 1, 8)),
    "T14": sections(1, 2, 3, 4, 5, 6, 7, 8, 9, (10, 7, 8)),
    "A21": sections(1, 2, 3, 4, 5, 6),
    "function fields": sections(1, 2, 3, 4, 5, 6, 7, 8, 10),
    "one semester": sections((1, 1, 8), (2, 1, 8), (3, 1, 6), (4, 1, 8), (5, 1, 7), (6, 1, 5), (11, 1, 7), (12, 1, 4)),
}
SHORT = {"milestone", "one semester"}   # the paths that read Chapter 11 over the p-adic numbers only
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x, name in SHORT) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the top row. Part II is
# below its right half, and Part IV is beside Part II. Part III is in the middle of the
# third row, and Part V is below it.
W, H = 5.0, 1.0
XS = [2.85, 8.75, 14.85, 20.75]
YS = [1.2, 3.8, 6.4, 9.0]
AT = {1: (XS[0], YS[3]), 2: (XS[1], YS[3]), 3: (XS[2], YS[3]), 4: (XS[3], YS[3]), 5: (XS[3], YS[2]),
      6: (XS[2], YS[2]), 7: (XS[2], YS[1]), 8: (XS[1], YS[1]), 9: (XS[1], YS[2]), 10: (XS[0], YS[2]),
      11: (XS[2], YS[0]), 12: (XS[3], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 8.2, 23.6, 10.4), "II": (12.0, 5.6, 23.6, 7.8), "III": (5.9, 3.0, 17.7, 5.2),
         "IV": (0.0, 5.6, 11.6, 7.8), "V": (12.0, 0.4, 23.6, 2.6)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
ROUTE = {(8, 10): [(BOX[8][0] - g, YS[1]), (XS[0], YS[1]), (XS[0], BOX[10][1] - g)]}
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

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in five labeled "
       "frames for the five parts. The box of Chapter 12, which has the milestone, is shaded. Part I is the top row, "
       "with 1, 2, 3 and 4 from left to right and an arrow from each to the next. In the second row Part II is on "
       "the right, with Chapter 5 below 4 and Chapter 6 to its left, and Part IV is on the left, with Chapter 9 and "
       "then Chapter 10. Part III is in the third row, with Chapter 7 below 6 and Chapter 8 to its left. Part V is "
       "at the bottom right, with Chapter 11 below 7 and Chapter 12 to its right. Arrows go from 4 down to 5, from 5 "
       "left to 6, from 6 left to 9 and down to 7, from 7 left to 8 and down to 11, and from 11 right to 12. An "
       "arrow goes from 8 left and then up to 10.")


@figure("t5-front-chapter-graph", size=(FULL, 2.8), alt=ALT)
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
