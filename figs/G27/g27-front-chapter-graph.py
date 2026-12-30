"""G27, front matter, fig:g27-chapter-graph. The twelve chapters of G27 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the uses from the
list of chapter prerequisites below (docs/plan/102_g27.md, Section 4), checks that they form no cycle, and draws only the
arrows that do not follow from a chain of others (the transitive reduction). It checks that the drawn arrows give back
every use. It also checks the reading paths of the front matter section by section: each path contains every section
that its sections use. The uses of the sections of Chapter 1 are those of the written chapter; the uses of the other
sections are those of the plan, and a section that the plan does not list uses no other section.
"""

from mhb.figlib import FULL, figure, tint

# The second line of box 8 ends in an empty TeX group, which prints nothing: it makes the label differ from the
# second line of box 4, so that a translation can give the two titles different second lines.
TITLES = {1: ("1 Peano curves",), 2: ("2 Paracompact", "spaces"), 3: ("3 Stone-Čech",),
          4: ("4 Covering", "dimension"), 5: ("5 Inductive", "dimensions"), 6: (r"6 $\mathbb{R}^n$ has", "dimension $n$"),
          7: ("7 Menger-Nöbeling",), 8: ("8 Cohomological", "dimension{}"), 9: ("9 Absolute", "retracts"),
          10: ("10 Continua and", "the pseudo-arc"), 11: ("11 Homogeneous", "continua"), 12: ("12 Hilbert cube",)}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6, 7], "III": [8, 9], "IV": [10, 11, 12]}
SEMESTER = {1, 2, 4, 5, 6, 7}   # the course of one semester, the shaded boxes
# The chapters that each chapter uses, from docs/plan/102_g27.md, Section 4.
USES = {4: [2, 3], 5: [4], 6: [1, 4, 5], 7: [4, 5, 6], 8: [2, 4], 9: [2], 10: [1], 11: [1, 10], 12: [9]}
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
assert ARROWS == [(1, 6), (1, 10), (2, 4), (2, 9), (3, 4), (4, 5), (4, 8), (5, 6), (6, 7), (9, 12), (10, 11)], ARROWS
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections that each section uses. Chapter 1 as written: 1.5 uses the map of 1.3 and the arcs of 1.4, 1.7 uses
# the corollary on Brouwer's theorem of 1.6, and 1.8 uses the Hilbert curve of 1.2, Lebesgue's curve of 1.5 and the
# thin images of 1.7. The other chapters as in the table of the plan.
SECTIONS = {c: 9 for c in TITLES}
SEC_USES = {
    (1, 5): [(1, 3), (1, 4)], (1, 7): [(1, 6)], (1, 8): [(1, 2), (1, 5), (1, 7)],
    (2, 3): [(2, 2)], (2, 4): [(2, 3)], (2, 5): [(2, 3)], (2, 6): [(2, 2)],
    (3, 3): [(3, 2)], (3, 4): [(3, 3)], (3, 5): [(3, 4)], (3, 6): [(3, 4)], (3, 7): [(3, 3)],
    (4, 3): [(4, 2)], (4, 4): [(3, 4), (4, 2)], (4, 5): [(2, 2), (4, 2)], (4, 6): [(2, 3), (2, 4), (4, 3)],
    (4, 7): [(2, 6), (4, 5)], (4, 8): [(4, 3), (4, 7)],
    (5, 2): [(4, 2)], (5, 3): [(5, 2)], (5, 4): [(5, 2), (5, 3)], (5, 5): [(5, 4)],
    (5, 6): [(4, 3), (4, 5), (5, 4), (5, 5)], (5, 7): [(5, 6)],
    (6, 3): [(4, 3), (4, 5), (5, 6), (6, 2)], (6, 4): [(1, 6), (6, 3)], (6, 5): [(5, 4), (6, 3)],
    (6, 6): [(4, 5), (5, 6)], (6, 8): [(5, 4), (6, 2)],
    (7, 4): [(4, 7), (5, 6), (7, 2), (7, 3)], (7, 5): [(5, 4), (6, 3), (7, 4)], (7, 6): [(6, 3), (7, 4)],
    (8, 2): [(2, 6)], (8, 3): [(8, 2)], (8, 4): [(4, 2), (4, 7), (8, 3)], (8, 5): [(4, 5), (8, 3)],
    (8, 6): [(4, 5), (8, 4), (8, 5)], (8, 7): [(8, 3), (8, 4)],
    (9, 3): [(2, 2)], (9, 4): [(9, 3)], (9, 5): [(9, 4)], (9, 6): [(9, 5)], (9, 7): [(2, 6), (9, 5), (9, 6)],
    (9, 8): [(9, 5)],
    (10, 2): [(1, 4)], (10, 3): [(10, 2)], (10, 4): [(10, 3)], (10, 5): [(10, 4)], (10, 6): [(10, 3)],
    (10, 7): [(10, 4), (10, 6)], (10, 8): [(10, 5), (10, 7)],
    (11, 2): [(10, 4)], (11, 4): [(11, 3)], (11, 5): [(1, 4), (11, 4)], (11, 6): [(10, 8)], (11, 7): [(10, 3)],
    (12, 3): [(9, 5), (12, 2)], (12, 4): [(12, 3)], (12, 6): [(9, 6), (12, 5)],
    (12, 7): [(9, 5), (12, 2), (12, 3), (12, 4), (12, 6)],
}
assert all(1 <= s <= SECTIONS[c] and all(1 <= t <= SECTIONS[d] for d, t in us) for (c, s), us in SEC_USES.items())
assert all(u < x for x, us in SEC_USES.items() for u in us)   # every use goes back
# The sections of a chapter use exactly the chapters that the chapter uses.
assert all({d for (c2, _), us in SEC_USES.items() if c2 == c for d, _ in us} - {c} == set(USES.get(c, []))
           for c in SECTIONS)


def sections(*parts):
    """The sections named by whole chapters and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        out |= {(p, s) for s in range(1, SECTIONS[p] + 1)} if isinstance(p, int) else \
            {(p[0], s) for s in range(p[1], p[2] + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((2, 2, 2), (2, 6, 6), (4, 2, 3), (4, 5, 5), (4, 7, 7), (5, 2, 6), (6, 2, 3), (7, 2, 4)),
    "dimension theory": sections((1, 6, 6), (2, 2, 6), (3, 2, 4), 4, 5, 6, 7, 8),
    "continua": sections(1, (10, 2, 8), (11, 2, 7)),
    "infinite-dimensional topology": sections((2, 2, 2), (2, 6, 6), (4, 2, 2), (5, 2, 4), (6, 2, 2), (6, 8, 8),
                                              (9, 2, 7), 12),
    "one semester": sections(1, 2, 4, 5, 6, 7) - {(1, 8), (2, 8), (4, 4), (5, 8), (6, 7), (7, 8)},
}
for name, p in PATHS.items():
    missing = {u for x in p for u in SEC_USES.get(x, [])} - p
    assert not missing, (name, sorted(missing))
# The paths as the plan wrote them miss these sections, which the text of the front matter adds.
assert {(5, 4), (5, 5)} <= PATHS["milestone"] and {(11, 3), (11, 4)} <= PATHS["continua"]
assert {u for x in PATHS["one semester"] for u in SEC_USES.get(x, [])} <= PATHS["one semester"]

# The layout, in the units of the canvas: (x, y) is the centre of a chapter box. Part I runs along the bottom. Part II
# is above it in two rows, Part III to its right in two rows, and Part IV along the top. Each arrow runs straight
# along a row, or straight up at the abscissa X[arrow] that lies in the widths of both boxes.
W, H = 6.0, 1.7
R0, R1, R2, R3 = 1.25, 4.9, 7.3, 11.0
AT = {1: (3.4, R0), 3: (10.4, R0), 2: (17.4, R0),
      4: (14.4, R1), 5: (7.4, R1), 6: (5.4, R2), 7: (12.4, R2),
      8: (24.4, R1), 9: (26.4, R0),
      10: (3.4, R3), 11: (10.4, R3), 12: (26.4, R3)}
X = {(1, 6): 3.4, (5, 6): 6.4, (1, 10): 1.4, (3, 4): 12.4, (2, 4): 15.9, (9, 12): 28.4}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
FRAME = {"I": (0.1, 0.1, 20.7, 3.1), "II": (2.1, 3.5, 17.7, 9.2), "III": (21.1, 0.1, 29.7, 6.75),
         "IV": (0.1, 9.6, 29.7, 12.8)}


def apart(p, q, gap=0.0):
    """True if the rectangles p and q are at least gap apart in one direction."""
    return p[2] + gap <= q[0] or q[2] + gap <= p[0] or p[3] + gap <= q[1] or q[3] + gap <= p[1]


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
    if (a, b) in X:   # straight up, in the widths of both boxes
        x = X[(a, b)]
        assert ay1 < by0 and max(ax0, bx0) + 0.4 <= x <= min(ax1, bx1) - 0.4, (a, b)
        SEG[(a, b)] = ((x, ay1), (x, by0))
    else:   # along a row
        assert AT[a][1] == AT[b][1], (a, b)
        y = AT[a][1]
        SEG[(a, b)] = ((ax1, y), (bx0, y)) if ax1 < bx0 else ((ax0, y), (bx1, y))
for (a, b), ((x0, y0), (x1, y1)) in SEG.items():   # no arrow meets a box other than its two ends
    seg = (min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
    assert all(apart(seg, BOX[n], 0.3) for n in BOX if n not in (a, b)), (a, b)
    if x0 == x1:   # an upright arrow keeps clear of the upright sides of the frames
        assert all(abs(x0 - f[0]) > 0.5 and abs(x0 - f[2]) > 0.5 for f in FRAME.values()), (a, b)
# Each part has its name in a top corner of its frame: (x, y, side) is the anchor and the side of the frame. The
# rectangle LABEL[p] is a generous estimate of the space of the name, and no box or arrow meets it.
CORNER = {"I": "right", "II": "left", "III": "left", "IV": "left"}
LABEL = {}
for p, (x0, y0, x1, y1) in FRAME.items():
    LABEL[p] = (x0 + 0.25, y1 - 0.8, x0 + 2.75, y1 - 0.05) if CORNER[p] == "left" else \
        (x1 - 2.75, y1 - 0.8, x1 - 0.25, y1 - 0.05)
    assert all(apart(LABEL[p], b, 0.1) for b in BOX.values()), p
    for (q0, q1) in SEG.values():
        assert apart(LABEL[p], (min(q0[0], q1[0]), min(q0[1], q1[1]), max(q0[0], q1[0]), max(q0[1], q1[1])), 0.2), p
for e in SEG:   # no two arrows cross
    for g in SEG:
        if e < g:
            (p0, p1), (q0, q1) = SEG[e], SEG[g]
            r = (min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1]))
            s = (min(q0[0], q1[0]), min(q0[1], q1[1]), max(q0[0], q1[0]), max(q0[1], q1[1]))
            assert set(e) & set(g) or apart(r, s, 0.3), (e, g)

ALT = ("Twelve boxes, one for each chapter of the book, with its number and a short title, in four labelled frames for "
       "the four parts. Chapters 1, 2, 4, 5, 6 and 7 are shaded. Part I runs along the bottom, with Chapters 1, 3 and 2 "
       "from left to right. Part II is above it in two rows: Chapter 4 stands above the gap between 3 and 2, with "
       "arrows up from 3 and from 2, and Chapter 5 is to its left, with an arrow from 4 to 5. In the upper row Chapter "
       "6 stands above 5, with arrows up from 5 and from 1, and Chapter 7 is to its right, with an arrow from 6 to 7. "
       "Part III is at the right: Chapter 9 is in the bottom row, with an arrow from 2, and Chapter 8 is above it, "
       "with an arrow from 4 along the row. Part IV runs along the top, with Chapters 10, 11 and 12. A long arrow "
       "goes up from 1 to 10 at the left edge, an arrow goes from 10 to 11, and a long arrow goes up from 9 to 12 at "
       "the right edge.")


@figure("g27-front-chapter-graph", size=(FULL, 2.4), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.25, color="muted", width=0.5, fill="white")
        if CORNER[p] == "left":
            c.text((x0 + 0.25, y1 - 0.4), f"Part {p}", pos="right", color="accent")
        else:
            c.text((x1 - 0.25, y1 - 0.4), f"Part {p}", pos="left", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        shaded = n in SEMESTER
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
