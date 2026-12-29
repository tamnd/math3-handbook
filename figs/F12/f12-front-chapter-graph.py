"""F12, front matter, fig:f12-chapter-graph. The twelve chapters of F12 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the uses from the
list of chapter uses below, checks that they form no cycle, and draws only the arrows that do not follow from a chain
of others (the transitive reduction). It checks that the drawn arrows give back every use. It checks the uses of the
sections in other chapters against the uses of the chapters, and it checks the reading paths of the front matter
section by section: each path contains every section of another chapter that its sections use. Inside a chapter a
section may use the sections before it, and the front matter says so. Last it checks the drawing: no arrow meets a
box other than its two ends, and no two arrows meet.
"""

import math

from mhb.figlib import FULL, figure, tint

TITLES = {1: "1 Sources", 2: "2 Mesopotamia", 3: "3 Greece", 4: "4 Archimedes", 5: "5 China, India",
          6: "6 Arabic", 7: "7 The cubic", 8: "8 Calculus", 9: "9 Euler", 10: "10 Rigor", 11: "11 Structure",
          12: "12 Hilbert"}
PARTS = {"I": [1], "II": [2, 3, 4], "III": [5, 6], "IV": [7, 8, 9], "V": [10, 11, 12]}
COLOR = {"I": "series1", "II": "series2", "III": "series3", "IV": "series4", "V": "series5"}
PART = {n: p for p, chs in PARTS.items() for n in chs}
MILESTONE = {2, 6, 7, 11}  # the chapters that hold the steps of the milestone
# The chapters that each chapter uses, from docs/plan/98_f12.md, Section 4.3. Chapter 1 uses none.
USES = {2: [1], 3: [1], 4: [3], 5: [1, 4], 6: [2, 3, 4], 7: [2, 3, 6], 8: [4, 5, 7], 9: [8], 10: [3, 9],
        11: [2, 6, 7], 12: [3, 10]}
assert all(u < c for c, us in USES.items() for u in us)   # no cycle: every use goes back


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(u, c) for c, us in USES.items() for u in us}
ALL = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in ALL and (m, b) in ALL for m in TITLES))
assert ARROWS == [(1, 2), (1, 3), (2, 6), (3, 4), (4, 5), (4, 6), (5, 8), (6, 7), (7, 8), (7, 11), (8, 9),
                  (9, 10), (10, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# Each chapter has nine sections. The sections that a section uses in other chapters, from the plan, Section 4.3.
SECTIONS = {n: 9 for n in TITLES}
TABLE = """
2.5:1.7; 2.6:1.4,1.5; 3.3:1.6; 4.4:3.7; 4.7:3.9; 5.4:4.3; 5.7:1.4; 5.9:4.3; 6.4:2.4,3.6; 6.6:4.7,4.8
7.2:2.2,3.3; 7.4:6.5,6.6; 8.2:7.8; 8.5:4.4,4.5; 8.8:5.9; 9.3:8.6; 10.4:9.3; 10.7:3.5; 11.2:7.4,7.7
11.9:2.4,6.3,6.6,7.4,7.7,11.2,11.4,11.5; 12.2:3.2; 12.6:10.7
"""


def sec(s):
    a, b = s.split(".")
    return int(a), int(b)


SEC_USES = {}
for item in TABLE.replace("\n", ";").split(";"):
    if item.strip():
        x, us = item.split(":")
        SEC_USES[sec(x.strip())] = [sec(u) for u in us.split(",") if u.strip()]
assert all(u < x and x[1] <= SECTIONS[x[0]] and u[1] <= SECTIONS[u[0]] for x, us in SEC_USES.items() for u in us)
# The sections of a chapter use only chapters that the chapter uses, and each chapter that the chapter uses is used
# by one of its sections.
SEC_CH = {(u, x[0]) for x, us in SEC_USES.items() for u, _ in us if u != x[0]}
for ch in SECTIONS:
    assert {u for u, c in SEC_CH if c == ch} == set(USES.get(ch, [])), ch


def sections(*parts):
    """The sections named by (chapter, section) pairs and by (chapter, first, last) ranges."""
    return {(p[0], s) for p in parts for s in range(p[1], p[-1] + 1)}


def chapters(*chs):
    return {(ch, s) for ch in chs for s in range(1, SECTIONS[ch] + 1)}


# The reading paths of the front matter contain every section that their sections use in other chapters.
PATHS = {
    "milestone": sections((1, 5), (1, 9), (2, 1, 2), (2, 4), (3, 6), (3, 9), (4, 7, 8), (6, 1), (6, 3, 6), (7, 1),
                          (7, 3, 7), (11, 1, 2), (11, 4, 6), (11, 9)),
    "cultures": chapters(1, 2, 5, 6) | sections((3, 6), (3, 9), (4, 3), (4, 7, 9)),
    "analysis": sections((1, 6), (3, 3, 5), (3, 7), (3, 9), (5, 9), (7, 8)) | chapters(4, 8, 9, 10),
    "geometry": sections((1, 6), (6, 5, 6), (7, 8), (8, 2), (9, 6, 7), (12, 2, 5), (12, 8)) | chapters(3, 4),
    "foundations": sections((1, 6), (3, 3, 5), (3, 7), (4, 5), (8, 6), (9, 3), (12, 6, 9)) | chapters(10),
    "one semester": chapters(1) | sections((2, 2, 6), (3, 3, 7), (3, 9), (4, 3, 5), (4, 7, 8), (5, 3), (5, 6, 9),
                                           (6, 3, 6), (7, 3, 8), (8, 2, 7), (9, 2, 5), (10, 3, 7), (11, 2, 5),
                                           (12, 3, 4), (12, 6)),
}
for name, path in PATHS.items():
    missing = {u for x in path for u in SEC_USES.get(x, []) if u[0] != x[0]} - path
    assert not missing, (name, missing)
    assert all(1 <= s <= SECTIONS[ch] for ch, s in path), name

# The layout, in the units of the canvas: (x, y) is the center of a chapter box, in six columns and three rows.
W, H = 3.8, 1.3
XS = [2.0 + 4.15 * k for k in range(6)]
YS = [1.0, 3.3, 5.6]
CELL = {1: (0, 1), 2: (1, 2), 6: (2, 2), 7: (3, 2), 11: (4, 2),
        8: (4, 1), 12: (5, 1),
        3: (1, 0), 4: (2, 0), 5: (3, 0), 9: (4, 0), 10: (5, 0)}
assert len(set(CELL.values())) == len(CELL) == len(TITLES)
AT = {n: (XS[i], YS[j]) for n, (i, j) in CELL.items()}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}

# Every arrow is straight from the edge of one box to the edge of the other, a gap away. It goes right or up or down,
# to the next column or row, or along a row or a column over empty cells, or one step on a diagonal.
GAP = 0.1


def exit_point(n, d, sign):
    """The point a gap outside box n on the ray from its center in the direction sign * d."""
    (x, y), (dx, dy) = AT[n], d
    t = min(W / 2 / abs(dx) if dx else math.inf, H / 2 / abs(dy) if dy else math.inf) + GAP
    return x + sign * t * dx, y + sign * t * dy


ROUTE = {}
for a, b in ARROWS:
    (ia, ja), (ib, jb) = CELL[a], CELL[b]
    assert ib >= ia   # no arrow goes to the left
    assert (abs(ib - ia), abs(jb - ja)) in {(1, 0), (0, 1), (1, 1)} or (ja == jb and all(
        (i, ja) not in CELL.values() for i in range(ia + 1, ib))) or (ia == ib and all(
            (ia, j) not in CELL.values() for j in range(min(ja, jb) + 1, max(ja, jb)))), (a, b)
    (ax, ay), (bx, by) = AT[a], AT[b]
    L = math.hypot(bx - ax, by - ay)
    d = ((bx - ax) / L, (by - ay) / L)
    ROUTE[a, b] = exit_point(a, d, 1), exit_point(b, d, -1)


def meets_box(p, q, box, pad=0.03):
    """Whether the segment pq meets the box, made larger by pad (clipping of the segment against the box)."""
    x0, y0, x1, y1 = box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad
    t0, t1 = 0.0, 1.0
    for dp, lo, hi, s in ((q[0] - p[0], x0, x1, p[0]), (q[1] - p[1], y0, y1, p[1])):
        if abs(dp) < 1e-12:
            if not lo <= s <= hi:
                return False
            continue
        u, v = sorted(((lo - s) / dp, (hi - s) / dp))
        t0, t1 = max(t0, u), min(t1, v)
    return t0 <= t1


def cross(p1, p2, q1, q2, eps=1e-9):
    """Whether two segments meet."""
    def o(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    d1, d2, d3, d4 = o(p1, p2, q1), o(p1, p2, q2), o(q1, q2, p1), o(q1, q2, p2)
    if max(abs(d1), abs(d2), abs(d3), abs(d4)) < eps:   # on one line: compare the shadows on both axes
        return all(max(min(p1[k], p2[k]), min(q1[k], q2[k])) <= min(max(p1[k], p2[k]), max(q1[k], q2[k])) + eps
                   for k in (0, 1))
    return d1 * d2 <= eps and d3 * d4 <= eps


for (a, b), (p, q) in ROUTE.items():
    assert not any(meets_box(p, q, BOX[n]) for n in TITLES if n not in (a, b)), (a, b)
    assert not meets_box(p, q, BOX[a], pad=0.0) and not meets_box(p, q, BOX[b], pad=0.0), (a, b)
for (e, (p, q)) in ROUTE.items():
    for (f, (r, s)) in ROUTE.items():
        if e < f:
            assert not cross(p, q, r, s), (e, f)

ALT = ("Twelve boxes, one for each chapter of the book, with its number, a short title and its part. The boxes of "
       "each part share a color. They stand in six columns and three rows. Chapter 1 stands alone at the left in "
       "the middle row. The top row has 2, 6, 7 and 11 from left to right. The bottom row has 3 below 2, 4 below 6, "
       "5 below 7, 9 below 11 and 10 at the right end. The middle row has, after Chapter 1, a gap of three columns, "
       "then 8 between 11 and 9, and 12 above 10. The boxes of Chapters 2, 6, 7 and 11, which hold the steps of the "
       "milestone, have a thick frame. From 1 one arrow goes up and to the right to 2, and one goes down and to the "
       "right to 3. In the top row arrows go right from 2 to 6, from 6 to 7 and from 7 to 11. In the bottom row "
       "arrows go right from 3 to 4, from 4 to 5 and from 9 to 10. One arrow goes up from 4, past the empty middle "
       "row, to 6. Arrows go down and to the right from 7 to 8, and up and to the right from 5 to 8. One arrow goes "
       "down from 8 to 9, and one goes up from 10 to 12.")


@figure("f12-front-chapter-graph", size=(FULL, 1.9), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[PART[n]]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=1.8 if n in MILESTONE else 0.6, fill=tint(col, 0.88))
        x, y = AT[n]
        c.text((x, y + 0.27), TITLES[n], size="footnotesize")
        c.text((x, y - 0.27), f"Part {PART[n]}", size="footnotesize", color="muted")
    for p, q in ROUTE.values():
        c.arrow(p, q, width=0.6)
