"""A17, front matter, fig:a17-chapter-graph. The thirteen chapters of A17 in their five parts, and the arrows
between the chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the uses from the
list of chapter prerequisites below (docs/plan/107_a17.md, Section 4) and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use. The uses
of the sections are those of the plan. A second list has the sections that point to an earlier result only in an
example, a remark or an exercise. A chapter that adds a use edits these lists.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: ("1 Unitary", "similarity"), 2: ("2 Weyl's inequalities",), 3: ("3 Majorization",),
          4: ("4 Schur-Horn", "theorem"), 5: ("5 Invariant", "norms"), 6: ("6 Perturbation",),
          7: ("7 Loewner order",), 8: ("8 Monotone", "functions"), 9: ("9 Total", "positivity"),
          10: ("10 Sums of", "matrices"), 11: ("11 Horn's", "conjecture"), 12: ("12 Interlacing", "families"),
          13: ("13 Kadison-Singer", "problem")}
PARTS = {"I": [1, 2], "II": [3, 4, 5, 6], "III": [7, 8, 9], "IV": [10, 11], "V": [12, 13]}
MILESTONE = {10, 11}   # the shaded boxes
# The chapters that each chapter uses, from docs/plan/107_a17.md, Section 4.
USES = {4: [2, 3], 5: [2, 3, 4], 6: [3, 5], 7: [2], 8: [1, 2, 7], 9: [5], 10: [2], 11: [10], 12: [2], 13: [12]}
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
assert ARROWS == [(1, 8), (2, 4), (2, 7), (2, 10), (2, 12), (3, 4), (4, 5), (5, 6), (5, 9), (7, 8), (10, 11),
                  (12, 13)], ARROWS
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections that each section uses in a definition or a proof, from the plan. Section 5.7 is in two pieces: (5, 7)
# is its part up to the proposition on compound matrices, and REST57 is the part after it.
REST57 = (5, 7.5)
SECTIONS = {1: 8, 2: 8, 3: 8, 4: 7, 5: 8, 6: 8, 7: 8, 8: 9, 9: 8, 10: 8, 11: 8, 12: 8, 13: 8}
SEC_USES = {
    (1, 3): [(1, 2)], (1, 6): [(1, 5)], (1, 7): [(1, 5)],
    (2, 5): [(2, 4)], (2, 6): [(2, 4)], (2, 7): [(2, 2), (2, 3), (2, 4)], (2, 8): [(2, 4)],
    (3, 2): [(3, 1)], (3, 3): [(3, 2)], (3, 4): [(3, 3)], (3, 5): [(3, 2), (3, 3), (3, 4)],
    (3, 6): [(3, 2), (3, 3), (3, 5)],
    (3, 7): [(3, 2), (3, 3), (3, 5)], (3, 8): [(3, 2), (3, 3)],
    (4, 2): [(3, 3), (3, 7)], (4, 3): [(3, 2), (3, 3), (3, 5), (4, 2)], (4, 4): [(2, 2), (3, 5)],
    (4, 5): [(2, 1), (2, 2), (2, 3), (3, 5), (3, 6), (4, 2)], (4, 6): [(2, 2), (2, 3), (3, 2)], (4, 7): [(2, 3), (4, 6)],
    (5, 1): [(2, 7)], (5, 2): [(2, 7), (3, 2), (3, 5), (3, 7)], (5, 3): [(3, 7), (5, 2)],
    (5, 4): [(2, 7), (3, 2), (4, 2), (5, 2)], (5, 5): [(2, 7), (3, 2), (3, 5), (3, 7), (4, 6), (5, 2)],
    (5, 6): [(2, 1), (2, 7), (5, 2), (5, 5)], REST57: [(2, 7), (3, 7), (5, 7)], (5, 8): [(2, 3), (2, 7), (5, 2)],
    (6, 4): [(3, 4), (6, 2)], (6, 5): [(6, 2)], (6, 6): [(5, 2), (5, 4)], (6, 7): [(5, 2), (5, 4), (6, 6)],
    (6, 8): [(6, 2)],
    (7, 2): [(7, 1)], (7, 3): [(2, 3), (7, 1), (7, 2)], (7, 4): [(7, 1), (7, 2)], (7, 5): [(7, 1), (7, 2), (7, 4)],
    (7, 6): [(7, 1), (7, 4)], (7, 7): [(7, 1), (7, 2), (7, 3)], (7, 8): [(7, 1), (7, 2)],
    (8, 1): [(7, 1), (7, 3)], (8, 2): [(2, 1), (7, 1), (7, 3)], (8, 3): [(7, 1), (7, 4), (8, 2)],
    (8, 4): [(1, 8), (7, 1), (7, 2), (7, 3), (8, 2)], (8, 5): [(7, 3), (8, 2), (8, 4)],
    (8, 6): [(7, 3), (8, 2), (8, 3), (8, 4), (8, 5)], (8, 7): [(8, 2), (8, 5), (8, 6)], (8, 8): [(8, 2), (8, 7)],
    (8, 9): [(7, 3), (7, 7), (8, 2), (8, 7)],
    (9, 3): [(9, 2)], (9, 4): [(9, 2)], (9, 5): [(9, 2), (9, 4)], (9, 6): [(9, 2), (9, 5)],
    (9, 7): [(5, 7), (9, 5), (9, 6)], (9, 8): [(9, 2)],
    (10, 2): [(2, 4)], (10, 3): [(2, 2), (2, 3), (10, 2)], (10, 4): [(10, 2), (10, 3)], (10, 5): [(10, 2), (10, 4)],
    (10, 6): [(10, 5)], (10, 7): [(10, 3), (10, 4), (10, 5), (10, 6)], (10, 8): [(10, 3), (10, 7)],
    (11, 1): [(10, 4)], (11, 2): [(10, 3), (10, 4)], (11, 3): [(10, 5), (11, 1), (11, 2)],
    (11, 4): [(10, 7), (11, 1), (11, 3)], (11, 6): [(11, 5)], (11, 7): [(11, 6)], (11, 8): [(11, 4), (11, 7)],
    (12, 3): [(12, 2)], (12, 5): [(2, 5), (12, 2), (12, 3), (12, 4)], (12, 7): [(12, 5), (12, 6)], (12, 8): [(12, 7)],
    (13, 2): [(12, 4)], (13, 3): [(12, 4), (13, 2)], (13, 4): [(12, 5), (13, 3)], (13, 5): [(12, 5), (13, 4)],
    (13, 6): [(13, 5)], (13, 7): [(13, 6)], (13, 8): [(13, 7)],
}
# The sections that point to an earlier result only in an example, a remark, an exercise or a second proof.
SEC_POINTS = {(1, 8): [(1, 5)], (2, 3): [(2, 2)], (2, 6): [(2, 2)], (4, 2): [(2, 2)], (4, 4): [(4, 2)],
              (4, 6): [(2, 6)], (6, 4): [(3, 5), (4, 6)], REST57: [(5, 3)], (7, 1): [(4, 5), (5, 7)],
              (7, 5): [(6, 5)], (8, 1): [(4, 5)], (8, 2): [(4, 5)], (8, 3): [(7, 6)], (8, 4): [(4, 5), (8, 3)],
              (8, 7): [(8, 1)], (8, 9): [(8, 4)], (10, 1): [(4, 7)], (10, 3): [(4, 6)], (10, 8): [(4, 6), (4, 7)]}
ALL = {(c, s) for c, n in SECTIONS.items() for s in range(1, n + 1)} | {REST57}
assert all(x in ALL and u in ALL and u < x for d in (SEC_USES, SEC_POINTS) for x, us in d.items() for u in us)
assert not any(set(SEC_USES.get(x, [])) & set(us) for x, us in SEC_POINTS.items())
# The sections of a chapter use exactly the chapters that the chapter uses.
assert all({d for (c2, _), us in SEC_USES.items() if c2 == c for d, _ in us} - {c} == set(USES.get(c, []))
           for c in SECTIONS)


def sections(*parts):
    """The sections named by whole chapters and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        c, first, last = (p, 1, SECTIONS[p]) if isinstance(p, int) else p
        out |= {x for x in ALL if x[0] == c and first <= x[1] <= last}
    return out


# The reading paths of the front matter contain every section that their sections use.
MILE = sections((2, 1, 4), 10, (11, 1, 4))
COURSE = sections((2, 1, 4), (2, 7, 7), (3, 1, 5), (3, 7, 7), (4, 1, 3), (4, 6, 6), (5, 1, 5), (6, 1, 4), (6, 6, 7),
                  (7, 1, 5))
PATHS = {
    "milestone": MILE,
    "saturation": MILE | sections((11, 5, 7)),
    "norms": sections(2, 3, 4, 5, 6),
    "order": sections((1, 8, 8), (2, 1, 4), (2, 7, 7), 7, 8),
    "total positivity": sections((5, 7, 7), 9),
    "polynomials": sections((2, 1, 5), 12, 13),
    "course, first end": COURSE | sections(10, (11, 1, 4)),
    "course, second end": COURSE | sections((1, 8, 8), (7, 7, 7), 8),
    "course, third end": COURSE | sections((2, 5, 5), 12, 13),
}
for name, p in PATHS.items():
    missing = {u for x in p for u in SEC_USES.get(x, [])} - p
    assert not missing, (name, sorted(missing))
assert REST57 not in PATHS["total positivity"]

# The layout, in the units of the canvas: (x0, y0, x1, y1) is the box of a chapter. Part II is at the left. At the right
# Part I is in the middle, with Part III above it along the whole width, and with Parts IV and V below it. Each arrow
# runs straight along a row, or straight up or down at the abscissa X[arrow] that lies in the widths of both boxes.
H = 1.7
R0, R1, R2, R3 = 1.25, 3.9, 7.15, 10.4
RM = 2.6   # the row of Chapters 3 and 6


def box(x0, x1, y):
    return (x0, y - H / 2, x1, y + H / 2)


BOX = {5: box(0.5, 6.5, R2), 4: box(7.6, 13.6, R2), 6: box(0.5, 6.5, RM), 3: box(7.6, 13.6, RM),
       2: box(15.1, 24.1, R2), 1: box(24.9, 29.3, R2),
       9: box(0.5, 6.5, R3), 7: box(15.1, 21.1, R3), 8: box(23.3, 29.3, R3),
       10: box(15.1, 21.1, R1), 11: box(15.1, 21.1, R0), 12: box(22.5, 29.3, R1), 13: box(22.5, 29.3, R0)}
AT = {n: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) for n, b in BOX.items()}
X = {(5, 9): 3.5, (5, 6): 3.5, (3, 4): 10.6, (2, 7): 18.1, (2, 10): 18.6, (2, 12): 23.4, (1, 8): 26.3,
     (10, 11): 18.1, (12, 13): 25.9}
FRAME = {"I": (14.7, 6.0, 29.7, 8.85), "II": (0.1, 0.1, 14.1, 8.85), "III": (0.1, 9.25, 29.7, 12.1),
         "IV": (14.7, 0.1, 21.5, 5.6), "V": (22.1, 0.1, 29.7, 5.6)}


def apart(p, q, gap=0.0):
    """True if the rectangles p and q are at least gap apart in one direction."""
    return p[2] + gap <= q[0] or q[2] + gap <= p[0] or p[3] + gap <= q[1] or q[3] + gap <= p[1]


def hull(s):
    """The smallest rectangle around a segment."""
    (x0, y0), (x1, y1) = s
    return (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


assert set(BOX) == set(TITLES)
assert all(apart(BOX[a], BOX[b], 0.6) for a in BOX for b in BOX if a < b)   # no two boxes come close
assert all(apart(FRAME[a], FRAME[b], 0.3) for a in FRAME for b in FRAME if a < b)   # nor two frames
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters and no other box
    f = FRAME[p]
    for n in BOX:
        inside = f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3]
        assert inside == (n in chs) and (inside or apart(f, BOX[n])), (p, n)

SEG = {}   # each arrow as a segment from the edge of one box to the edge of the other
for a, b in ARROWS:
    (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = BOX[a], BOX[b]
    if (a, b) in X:   # straight up or down, in the widths of both boxes
        x = X[(a, b)]
        assert max(ax0, bx0) + 0.4 <= x <= min(ax1, bx1) - 0.4, (a, b)
        SEG[(a, b)] = ((x, ay1), (x, by0)) if ay1 < by0 else ((x, ay0), (x, by1))
    else:   # along a row
        assert AT[a][1] == AT[b][1], (a, b)
        y = AT[a][1]
        SEG[(a, b)] = ((ax1, y), (bx0, y)) if ax1 < bx0 else ((ax0, y), (bx1, y))
for (a, b), s in SEG.items():   # no arrow meets a box other than its two ends
    assert all(apart(hull(s), BOX[n], 0.3) for n in BOX if n not in (a, b)), (a, b)
    if s[0][0] == s[1][0]:   # an upright arrow keeps clear of the upright sides of the frames
        assert all(abs(s[0][0] - f[0]) > 0.5 and abs(s[0][0] - f[2]) > 0.5 for f in FRAME.values()), (a, b)
# Each part has its name in a top corner of its frame. The rectangle LABEL[p] is a generous estimate of the space of
# the name, and no box or arrow meets it.
CORNER = {"I": "right", "II": "left", "III": "left", "IV": "left", "V": "right"}
LABEL = {}
for p, (x0, y0, x1, y1) in FRAME.items():
    LABEL[p] = (x0 + 0.25, y1 - 0.8, x0 + 2.75, y1 - 0.05) if CORNER[p] == "left" else \
        (x1 - 2.75, y1 - 0.8, x1 - 0.25, y1 - 0.05)
    assert all(apart(LABEL[p], b, 0.04) for b in BOX.values()), p
    assert all(apart(LABEL[p], hull(s), 0.2) for s in SEG.values()), p
for e in SEG:   # no two arrows cross
    for g in SEG:
        assert e >= g or set(e) & set(g) or apart(hull(SEG[e]), hull(SEG[g]), 0.3), (e, g)

ALT = ("Thirteen boxes, one for each chapter of the book, with its number and a short title, in five labeled frames "
       "for the five parts. Chapters 10 and 11 are shaded. Part I is at the right in the middle, with a wide box for "
       "Chapter 2 and Chapter 1 to its right. Four arrows leave Chapter 2: to 4 at the left, up to 7, and down to 10 "
       "and to 12. Part II is at the left. Chapters 5 and 4 are in its upper row, and Chapters 6 and 3 are below "
       "them. Arrows go from 3 up to 4, from 4 to 5, and from 5 down to 6. Part III runs along the top, with "
       "Chapters 9, 7 and 8 from left to right. Arrows go up from 5 to 9 and from 1 to 8, and one goes from 7 to 8. "
       "Part IV is below Part I, with an arrow from 10 down to 11. Part V is to its right, with an arrow from 12 "
       "down to 13.")


@figure("a17-front-chapter-graph", size=(FULL, 2.45), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.25, color="muted", width=0.5, fill="white")
        if CORNER[p] == "left":
            c.text((x0 + 0.25, y1 - 0.4), f"Part {p}", pos="right", color="accent")
        else:
            c.text((x1 - 0.25, y1 - 0.4), f"Part {p}", pos="left", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        shaded = n in MILESTONE
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="accent" if shaded else "ink", width=0.6,
                       fill=tint("accent", 0.88) if shaded else "white")
        x, y = AT[n]
        lines = TITLES[n]
        for i, words in enumerate(lines):
            c.text((x, y + 0.38 * (len(lines) - 1) - 0.76 * i), words)
    g = 0.08
    for (a, b), ((x0, y0), (x1, y1)) in SEG.items():
        dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
        c.arrow((x0 + g * dx, y0 + g * dy), (x1 - g * dx, y1 - g * dy), width=0.6)
