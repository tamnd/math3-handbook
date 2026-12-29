"""A14, front matter, fig:a14-chapter-graph. The twelve chapters of A14 and the arrows between them.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the uses from the
list of chapter uses below, checks that they form no cycle, and draws only the arrows that do not follow from a chain
of others (the transitive reduction). It checks that the drawn arrows give back every use. It checks the uses of the
sections against the uses of the chapters, and it checks the reading paths of the front matter section by section:
each path contains every section that its sections use. Last it checks the drawing: no arrow meets a box other than
its two ends, and no two arrows meet.
"""

import math

from mhb.figlib import FULL, figure, tint

TITLES = {1: "1 Lattices", 2: "2 Distributive", 3: "3 Stone", 4: "4 Priestley", 5: "5 Hölder",
          6: "6 Congruences", 7: "7 Birkhoff HSP", 8: "8 Mal'cev", 9: "9 Jónsson", 10: "10 Clones",
          11: "11 Pol and Inv", 12: "12 Post"}
PARTS = {"I": [1, 2, 3, 4, 5], "II": [6, 7, 8, 9], "III": [10, 11, 12]}
COLOR = {"I": "series1", "II": "series2", "III": "series3"}
PART = {n: p for p, chs in PARTS.items() for n in chs}
MILESTONE = {7}  # the chapter that has the milestone
# The chapters that each chapter uses, from docs/plan/99_a14.md, Section 4. Chapter 1 uses none.
USES = {2: [1], 3: [1, 2], 4: [1, 2, 3], 5: [1, 2], 6: [1, 2], 7: [1, 6], 8: [1, 2, 6, 7], 9: [2, 6, 7, 8],
        10: [1, 6, 7, 8, 9], 11: [1, 9, 10], 12: [2, 10, 11]}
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
assert ARROWS == [(1, 2), (2, 3), (2, 5), (2, 6), (3, 4), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses, from the plan, Section 4. The opening sections,
# and the sections that prove nothing or only state, have no line there.
SECTIONS = {1: 9, 2: 9, 3: 9, 4: 9, 5: 9, 6: 9, 7: 9, 8: 8, 9: 9, 10: 8, 11: 9, 12: 9}
TABLE = """
1.2:; 1.3:1.2; 1.4:1.2; 1.5:1.4; 1.6:1.4; 1.7:1.4,1.6; 1.8:1.4,1.6
2.2:1.2; 2.3:2.2; 2.4:2.2; 2.5:2.3; 2.6:1.3,2.2; 2.7:2.6; 2.8:1.3,2.7
3.2:1.3,2.6; 3.3:; 3.4:3.2,3.3; 3.5:3.4; 3.6:3.4,3.5; 3.7:3.4,3.5,3.6; 3.8:1.4,3.4,3.5
4.2:3.3; 4.3:2.6,2.7,4.2; 4.4:2.6,4.3; 4.5:4.4; 4.6:3.6,4.5
5.2:; 5.3:2.5,5.2; 5.4:5.2; 5.5:5.4; 5.6:5.2; 5.7:5.2; 5.8:5.5
6.2:1.6,1.7; 6.3:6.2; 6.4:6.3; 6.5:6.4; 6.6:1.7,6.4; 6.7:6.4,6.5; 6.8:6.5,6.6
7.2:6.3; 7.3:6.4; 7.4:1.8,7.3; 7.5:6.3,6.5,7.2,7.3; 7.6:7.4,7.5; 7.7:6.5,7.3,7.4; 7.8:7.5
8.2:2.2,6.6; 8.3:7.5,8.2; 8.4:8.3; 8.5:7.5; 8.6:2.4,8.5
9.2:6.6,7.5,8.5; 9.3:6.3; 9.4:6.8,9.3; 9.5:2.5,9.4; 9.6:8.3,9.2; 9.7:6.2,7.3; 9.8:9.7
10.2:1.7; 10.3:7.8,10.2; 10.4:10.2,10.3; 10.5:7.6,10.3; 10.6:8.3,9.2,10.5; 10.7:10.2
11.2:10.4; 11.3:10.4,11.2; 11.4:11.2,11.3; 11.5:1.8,11.3,11.4; 11.6:9.7,11.5
12.2:2.8,10.2; 12.3:12.2; 12.4:12.2; 12.5:12.3,12.4; 12.7:10.2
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
# The sections with no line in the table of the plan.
NO_LINE = {(1, 9), (2, 9), (3, 9), (4, 7), (4, 8), (4, 9), (5, 9), (6, 9), (7, 9), (8, 7), (8, 8), (9, 9), (10, 8),
           (11, 7), (11, 8), (11, 9), (12, 6), (12, 8), (12, 9)}
assert {(ch, s) for ch, n in SECTIONS.items() for s in range(2, n + 1)} - set(SEC_USES) == NO_LINE
# The sections of a chapter use only chapters that the chapter uses, and each use of a chapter comes from a use by
# one of its sections, directly or through a chain of such uses. There are two exceptions, and the plan names both.
# Chapter 6 uses Chapter 2 only in Section 6.8, which gets the representation of Chapter 2 again as an example. Chapter
# 12 uses Chapter 11 only in Section 12.6, which has no line in the table, since it only states.
SEC_CH = {(u, ch) for x, us in SEC_USES.items() for ch in [x[0]] for u, _ in us if u != ch}
EXAMPLE_ONLY = {(2, 6), (11, 12)}
for ch in SECTIONS:
    direct = {u for u, c in SEC_CH if c == ch}
    assert direct <= set(USES.get(ch, [])), ch
    for u in USES.get(ch, []):
        found = u in direct or any((u, v) in reach(SEC_CH) for v in direct)
        assert found != ((u, ch) in EXAMPLE_ONLY), (u, ch)


def sections(*parts):
    """The sections named by (chapter, section) pairs and by (chapter, first, last) ranges."""
    return {(p[0], s) for p in parts for s in range(p[1], p[-1] + 1)}


# The reading paths of the front matter contain every section that their sections use.
MILESTONE_PATH = sections((1, 2, 4), (1, 6, 8), (6, 2, 5), (7, 2, 6))
PATHS = {
    "milestone": MILESTONE_PATH,
    "lattices and duality": sections((1, 2, 9), (2, 2, 9), (3, 2, 9), (4, 2, 9)),
    "ordered groups": sections((1, 2, 4), (2, 2, 5), (5, 2, 9)),
    "the way to A22": sections((1, 2, 4), (1, 6, 8), (2, 2), (6, 2, 6), (7, 2, 6), (7, 8), (8, 2, 3), (8, 5),
                               (9, 2), (9, 7), (10, 2, 6), (11, 2, 6)),
    "one semester": sections((1, 2, 9), (2, 2, 9), (6, 2, 9), (7, 2, 9), (8, 2, 3), (8, 5), (9, 2, 4), (10, 2, 6)),
}
for name, path in PATHS.items():
    missing = {u for x in path for u in SEC_USES.get(x, [])} - path
    assert not missing, (name, missing)
    assert all(s <= SECTIONS[ch] for ch, s in path), name

# The layout, in the units of the canvas: (x, y) is the center of a chapter box, in six columns and three rows.
W, H = 3.8, 1.3
XS = [2.0 + 4.15 * k for k in range(6)]
YS = [1.0, 3.3, 5.6]
CELL = {1: (0, 2), 2: (1, 2), 3: (2, 2), 4: (3, 2),
        6: (1, 1), 5: (2, 1), 12: (5, 1),
        7: (1, 0), 8: (2, 0), 9: (3, 0), 10: (4, 0), 11: (5, 0)}
assert len(set(CELL.values())) == len(CELL) == len(TITLES)
AT = {n: (XS[i], YS[j]) for n, (i, j) in CELL.items()}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}

# Every arrow is straight from the edge of one box to the edge of the other, a gap away. It goes right or up or down,
# to the next column or row, or one step on a diagonal.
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
    assert (abs(ib - ia), abs(jb - ja)) in {(1, 0), (0, 1), (1, 1)}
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
       "each part share a color. They stand in three rows. The top row has 1, 2, 3 and 4 from left to right. The "
       "middle row has 6 below 2, 5 below 3, and 12 at the far right. The bottom row has 7 below 6, then 8, 9, 10 "
       "and 11. The box of Chapter 7, which has the milestone, has a thick frame. In the top row arrows go right "
       "from 1 to 2, from 2 to 3 and from 3 to 4. An arrow goes down from 2 to 6, and one goes down and to the right "
       "from 2 to 5. An arrow goes down from 6 to 7. In the bottom row arrows go right from 7 to 8, from 8 to 9, "
       "from 9 to 10 and from 10 to 11. One arrow goes up from 11 to 12.")


@figure("a14-front-chapter-graph", size=(FULL, 1.9), alt=ALT)
def chapter_graph(c):
    for n, (x0, y0, x1, y1) in BOX.items():
        col = COLOR[PART[n]]
        c.rounded_rect(x0, y0, x1, y1, 0.15, color=col, width=1.8 if n in MILESTONE else 0.6, fill=tint(col, 0.88))
        x, y = AT[n]
        c.text((x, y + 0.27), TITLES[n], size="footnotesize")
        c.text((x, y - 0.27), f"Part {PART[n]}", size="footnotesize", color="muted")
    for p, q in ROUTE.values():
        c.arrow(p, q, width=0.6)
