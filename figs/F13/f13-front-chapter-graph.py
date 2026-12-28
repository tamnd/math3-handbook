"""F13, front matter, fig:f13-chapter-graph. The twelve chapters of F13 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses or names the first. The program finds the uses
from the list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not
follow from a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also
checks the reading paths of the front matter section by section: each path contains every section that the main results
of its sections use. NAMED has the sections that point to an earlier result only in a comparison, a remark or a side
result that nothing later on the path needs, and a path can leave these out.
POINTS has the sections that repeat a definition in full and say where it was first, and these give no arrow. Last it
checks the drawing: no arrow runs through a box, and no two arrows cross.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Hilbert's program", 2: "Cut elimination", 3: "Ordinal notations", 4: "Gentzen's proof",
          5: "Provable totality", 6: "Independence", 7: "Dialectica", 8: "Fragments", 9: "Polynomial time",
          10: "Second order", 11: "Predicativity", 12: "Impredicativity"}
PARTS = {"I": [1, 2], "II": [3, 4, 5, 6], "III": [7, 8, 9], "IV": [10, 11, 12]}
MILESTONE = {4, 5}  # the chapters that have the milestone
# The chapters that each chapter uses, from the section plans of docs/plan/86_f13.md, Sections 3 and 4.
USES = {2: [1], 3: [1], 4: [1, 2, 3], 5: [1, 3, 4], 6: [3, 4, 5], 7: [1, 4, 5], 8: [1, 2, 3, 4, 5], 9: [8], 10: [4, 8],
        11: [3, 4, 10], 12: [2, 3, 4, 5, 10, 11]}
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
assert ARROWS == [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (5, 7), (5, 8), (8, 9), (8, 10), (10, 11),
                  (11, 12)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. An empty list says that the section needs nothing
# before it, and a section that the list does not name uses the section before it.
SECTIONS = {c: 9 for c in TITLES}
SEC_USES = {
    (1, 3): [(1, 2)], (1, 5): [(1, 2), (1, 4)], (1, 7): [(1, 5)], (1, 8): [(1, 6)], (1, 9): [(1, 3), (1, 4)],
    (2, 3): [(1, 3), (2, 2)], (2, 5): [(1, 6), (2, 4)], (2, 6): [(2, 3), (2, 5)], (2, 7): [(2, 3)], (2, 8): [(2, 4)],
    (2, 9): [(2, 8)],
    (3, 4): [(3, 2)], (3, 6): [(1, 5), (3, 3), (3, 5)], (3, 8): [(3, 3)], (3, 9): [(3, 6)],
    (4, 1): [(1, 5), (2, 3)], (4, 2): [(2, 2), (3, 6), (4, 1)], (4, 5): [(2, 3), (3, 3), (4, 4)], (4, 7): [(4, 2)],
    (4, 8): [(4, 5)], (4, 9): [(2, 9), (3, 9), (4, 8)],
    (5, 2): [(1, 5), (5, 1)], (5, 3): [(3, 5), (5, 1)], (5, 5): [(4, 7), (5, 2), (5, 4)], (5, 6): [(3, 4), (5, 4)],
    (5, 7): [(4, 8), (5, 5), (5, 6)], (5, 9): [(3, 9), (4, 9), (5, 7)],
    (6, 2): [(5, 4), (6, 1)], (6, 3): [(3, 6), (4, 7), (5, 7), (6, 2)], (6, 4): [(3, 3), (3, 4), (6, 1)],
    (6, 5): [(3, 5), (3, 6), (5, 7), (6, 3), (6, 4)],
    (6, 6): [], (6, 7): [(5, 7), (6, 2), (6, 6)], (6, 9): [(3, 9), (6, 5), (6, 7)],
    (7, 2): [(1, 3), (1, 4), (7, 1)], (7, 3): [(1, 4), (5, 2), (7, 2)], (7, 4): [(5, 2), (7, 3)],
    (7, 5): [(1, 3), (7, 3)], (7, 7): [(1, 3), (7, 2), (7, 6)], (7, 8): [(5, 2), (5, 7), (7, 4), (7, 7)],
    (7, 9): [(7, 7)],
    (8, 3): [(1, 3), (1, 4), (8, 2)], (8, 4): [(2, 2), (2, 3), (8, 3)], (8, 5): [(1, 3), (5, 2), (8, 3), (8, 4)],
    (8, 6): [(1, 5), (2, 2), (8, 3), (8, 4)],
    (8, 7): [(3, 4), (4, 4), (4, 7), (4, 8), (5, 3), (5, 5), (5, 6), (5, 7), (8, 4), (8, 5)],
    (8, 8): [(8, 6), (8, 7)], (8, 9): [(5, 3), (8, 5)],
    (9, 2): [(8, 2), (9, 1)], (9, 3): [(9, 1)], (9, 7): [(8, 4), (8, 5), (9, 6)], (9, 9): [(9, 7)],
    (10, 2): [(8, 2), (8, 3), (10, 1)], (10, 4): [(8, 2), (8, 3), (10, 2), (10, 3)], (10, 5): [(8, 2), (10, 3), (10, 4)],
    (10, 7): [(4, 2), (4, 6), (4, 7), (8, 2), (10, 4)], (10, 8): [(4, 6), (8, 5), (10, 6), (10, 7)],
    (10, 9): [(10, 1), (10, 5)],
    (11, 3): [(3, 2), (11, 2)], (11, 4): [(3, 2), (10, 2), (10, 4), (10, 8), (11, 3)], (11, 5): [(4, 3), (10, 4)],
    (11, 6): [(3, 3), (4, 3), (4, 5), (11, 2), (11, 5)], (11, 7): [(4, 2), (4, 3), (4, 6), (10, 8), (11, 3), (11, 6)],
    (11, 8): [(10, 8), (11, 2), (11, 7)], (11, 9): [(11, 3), (11, 8)],
    (12, 2): [(2, 2), (4, 2), (4, 6), (12, 1)], (12, 3): [(11, 2), (12, 1)], (12, 4): [(3, 2), (11, 3), (12, 3)],
    (12, 5): [(4, 3), (4, 5), (4, 6), (12, 2), (12, 3)], (12, 6): [(4, 7), (12, 2), (12, 3), (12, 4)],
    (12, 7): [(10, 8), (11, 8), (12, 2), (12, 4), (12, 5)],
    (12, 8): [(4, 6), (4, 7), (10, 7), (10, 8), (11, 7), (12, 5), (12, 6), (12, 7)],
    (12, 9): [(11, 3), (12, 2), (12, 3), (12, 4)],
}
# Results that a section uses only in a comparison, a remark or a side result. A reading path can leave these out.
NAMED = {(4, 6): [(3, 7)], (4, 7): [(4, 5), (4, 6)], (4, 8): [(4, 6), (4, 7)], (6, 1): [(5, 3)], (6, 4): [(3, 8)],
         (6, 8): [(6, 3), (6, 5)], (7, 4): [(1, 6)], (7, 7): [(1, 5), (4, 8)], (8, 1): [(1, 3)],
         (8, 3): [(1, 5)], (8, 8): [(1, 3), (1, 5)], (9, 1): [(8, 5)],
         (9, 6): [(8, 2)], (9, 9): [(8, 9)], (10, 7): [(8, 6)], (11, 1): [(4, 6), (4, 7)],
         (11, 7): [(4, 7)], (12, 1): [(11, 5)], (12, 8): [(4, 8), (5, 7)]}
# Sections that give a definition in full and only point to an earlier section that has it too. This is no use.
POINTS = {(11, 8): [(6, 8)]}
for uses in (SEC_USES, NAMED, POINTS):   # every section uses and names only sections before it
    assert all(u < x and x[1] <= SECTIONS[x[0]] and u[1] <= SECTIONS[u[0]] for x, us in uses.items() for u in us)


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


# The sections of a chapter use or name exactly the chapters that the chapter uses.
for c in SECTIONS:
    assert {u for s in range(1, SECTIONS[c] + 1) for u, _ in sec_uses(c, s) | set(NAMED.get((c, s), []))} - {c} \
        == set(USES.get(c, [])), c


def sections(*parts):
    """The sections named by whole chapters, by (chapter, section) pairs and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        c, first, last = (p, 1, SECTIONS[p]) if isinstance(p, int) else (p[0], p[1], p[-1])
        out |= {(c, s) for s in range(first, last + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
MILESTONE_PATH = sections((1, 1, 5), (2, 1, 3), (3, 1, 6), (4, 1, 8), (5, 1, 7))
PATHS = {
    "milestone": MILESTONE_PATH,
    "not provable in PA": sections((1, 1, 5), (2, 1, 3), (3, 1, 6), (4, 1, 5), (4, 7, 8), (5, 1, 7), (6, 1, 7)),
    "programs": sections((1, 1, 6), (2, 1, 5), (3, 1, 6), (4, 1, 5), (4, 7, 8), (5, 1, 7), 7, (8, 1, 5), (9, 1, 7)),
    "ordinals": sections((1, 1, 5), (2, 1, 3), 3, (4, 1, 7), (5, 1, 2), (8, 1, 5), (10, 1, 8), (11, 1, 8), (12, 1, 8)),
    "F20": sections((1, 1, 5), (2, 1, 3), (3, 1, 6), (3, 8), (4, 1, 7), (5, 1, 2), (8, 1, 5), 10, (11, 1, 8)),
    "F22": sections((1, 1, 6), (2, 1, 5), (3, 1, 6), (4, 1, 5), (4, 7, 8), (5, 1, 7), 7, (8, 1, 5)),
    "D24": sections((1, 1, 5), (2, 1, 4), (2, 8), (5, 1, 2), (8, 1, 5), 9),
    "one semester": MILESTONE_PATH | sections((2, 4), (6, 1, 3)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)

# The layout, in the units of the canvas: (x, y) is the center of a chapter box. Part I is the upper part of the first
# column, Part II is the square of four boxes next to it, Part III is the column on the right, and Part IV is the bottom
# row, from right to left.
W, H = 5.0, 1.0
XS = [2.75, 8.5, 14.25, 20.75]
YS = [1.2, 3.8, 6.4]
AT = {1: (XS[0], YS[2]), 2: (XS[0], YS[1]), 3: (XS[1], YS[2]), 4: (XS[1], YS[1]), 5: (XS[2], YS[1]), 6: (XS[2], YS[2]),
      7: (XS[3], YS[2]), 8: (XS[3], YS[1]), 9: (XS[3], YS[0]), 10: (XS[2], YS[0]), 11: (XS[1], YS[0]),
      12: (XS[0], YS[0])}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, 3.0, 5.5, 7.8), "II": (5.75, 3.0, 17.05, 7.8), "III": (17.9, 0.4, 23.6, 7.8),
         "IV": (0.0, 0.4, 17.05, 2.6)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p

# The path of each arrow, from the edge of one box to the edge of the other, a gap g away.
g = 0.08
# The arrow from 5 to 7 runs between the rows at the height UP, and the arrow from 8 to 10 at the height DOWN.
UP, DOWN = 5.1, 2.8
OUT, LEFT = XS[2] + 1.6, XS[3] - 1.6
ROUTE = {(5, 7): [(OUT, BOX[5][3] + g), (OUT, UP), (XS[3], UP), (XS[3], BOX[7][1] - g)],
         (8, 10): [(LEFT, BOX[8][1] - g), (LEFT, DOWN), (XS[2], DOWN), (XS[2], BOX[10][3] + g)]}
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
       "frames for the four parts. The boxes of Chapters 4 and 5, which have the milestone, are shaded. Part I is at the "
       "top left, with 1 above 2. Part II is to its right, with 3 and 6 in the upper row and 4 and 5 in the lower row. "
       "Part III is a column on the right, with 7 at the top, 8 in the middle and 9 at the bottom. Part IV is the bottom "
       "row, with 12, 11 and 10 from left to right. Arrows go from 1 down to 2 and right to 3. Arrows go from 2 right to 4 "
       "and from 3 down to 4. Arrows go from 4 right to 5, from 5 up to 6 and from 5 right to 8. An arrow goes from 5 "
       "between the rows to 7. An arrow goes from 8 down to 9. An arrow goes from 8 below Part II and down to 10. Arrows "
       "go from 10 left to 11 and from 11 left to 12.")


@figure("f13-front-chapter-graph", size=(FULL, 2.1), alt=ALT)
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
