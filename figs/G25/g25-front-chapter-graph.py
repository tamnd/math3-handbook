"""G25, front matter, fig:g25-chapter-graph. The twelve chapters of G25 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program takes the uses of the
sections from the table of docs/plan/108_g25.md, Section 4, derives the uses of the chapters, checks that they form no
cycle, and draws only the arrows that do not follow from a chain of others (the transitive reduction). It checks that
the drawn arrows give back every use. It also checks the reading paths of the front matter section by section: each
path contains every section that its sections use. A section that the table does not list uses no other section.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: ("1 Axioms for", "planes"), 2: ("2 Desargues and", "coordinates"), 3: ("3 Projective", "spaces"),
          4: ("4 Fundamental", "theorem"), 5: ("5 Finite", "planes{}"), 6: ("6 Non-Desar-", "guesian planes"),
          7: ("7 Polar spaces",), 8: ("8 Generalized", "polygons"), 9: ("9 The Feit-Higman", "theorem{}"),
          10: ("10 Coxeter groups",), 11: ("11 Buildings and", "BN-pairs"), 12: ("12 The Bruhat-Tits", "tree")}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6], "III": [7, 8, 9], "IV": [10, 11, 12]}
SECTIONS = {1: 9, 2: 7, 3: 7, 4: 8, 5: 9, 6: 9, 7: 8, 8: 9, 9: 7, 10: 9, 11: 9, 12: 9}
SEC_USES = {
    (1, 3): [(1, 2)], (1, 5): [(1, 2)], (1, 7): [(1, 2)], (1, 8): [(1, 6), (1, 7)],
    (2, 3): [(1, 7)], (2, 4): [(1, 7), (2, 2), (2, 3)], (2, 5): [(2, 2), (2, 4)], (2, 6): [(2, 2), (2, 4)],
    (2, 7): [(2, 2), (2, 4), (2, 6)],
    (3, 3): [(3, 2)], (3, 4): [(2, 2), (2, 4), (3, 3)], (3, 5): [(1, 7), (3, 3), (3, 4)],
    (3, 6): [(2, 4), (2, 7), (3, 3), (3, 4), (3, 5)], (3, 7): [(3, 2)],
    (4, 2): [(3, 2), (3, 3)], (4, 3): [(4, 2)], (4, 4): [(4, 2), (4, 3)], (4, 5): [(1, 7), (3, 5)], (4, 6): [(4, 2)],
    (4, 7): [(3, 3), (4, 2)], (4, 8): [(4, 2)],
    (5, 2): [(1, 2)], (5, 3): [(5, 2)], (5, 5): [(5, 4)], (5, 6): [(5, 2)], (5, 7): [(5, 2), (5, 4)],
    (5, 8): [(5, 7)], (5, 9): [(5, 4)],
    (6, 3): [(2, 2), (2, 3), (6, 2)], (6, 4): [(2, 4), (6, 3)], (6, 5): [(6, 4)], (6, 6): [(1, 6), (5, 6), (6, 3)],
    (6, 8): [(2, 3), (6, 2), (6, 3), (6, 7)],
    (7, 2): [(1, 2)], (7, 3): [(7, 2)], (7, 4): [(3, 2), (7, 2)], (7, 5): [(3, 3), (7, 4)], (7, 6): [(7, 3), (7, 5)],
    (7, 7): [(3, 3), (7, 3), (7, 5)],
    (8, 2): [(1, 2)], (8, 3): [(8, 2)], (8, 4): [(7, 2), (7, 3), (7, 6), (7, 7), (8, 2), (8, 3)],
    (8, 5): [(5, 4), (8, 3)], (8, 6): [(8, 3)], (8, 7): [(6, 7)], (8, 8): [(8, 3), (8, 7)],
    (9, 2): [(8, 3)], (9, 3): [(9, 2)], (9, 4): [(9, 2), (9, 3)], (9, 5): [(8, 3), (9, 4)],
    (9, 6): [(8, 3), (8, 8), (9, 5)], (9, 7): [(8, 3), (8, 5)],
    (10, 3): [(10, 2)], (10, 4): [(10, 3)], (10, 5): [(10, 2), (10, 4)], (10, 6): [(10, 5)],
    (10, 7): [(10, 5), (10, 6)], (10, 8): [(10, 3), (10, 4), (10, 5), (10, 7)], (10, 9): [(10, 5), (10, 7)],
    (11, 2): [(10, 5), (10, 6), (10, 9)], (11, 3): [(8, 3), (11, 2)],
    (11, 4): [(3, 3), (7, 4), (7, 5), (10, 8), (11, 2)], (11, 5): [(10, 5), (11, 2)],
    (11, 6): [(10, 7), (11, 2), (11, 5)], (11, 7): [(10, 5), (10, 7)], (11, 8): [(11, 2), (11, 5), (11, 7)],
    (11, 9): [(9, 5), (11, 3), (11, 6), (11, 7), (11, 8)],
    (12, 3): [(12, 2)], (12, 4): [(12, 2), (12, 3)], (12, 5): [(11, 3), (11, 8), (12, 2), (12, 3), (12, 4)],
    (12, 6): [(12, 3)], (12, 7): [(12, 3), (12, 6)], (12, 8): [(12, 2), (12, 3), (12, 6)],
}
assert all(1 <= s <= SECTIONS[c] and all(1 <= t <= SECTIONS[d] for d, t in us) for (c, s), us in SEC_USES.items())
assert all(u < x for x, us in SEC_USES.items() for u in us)   # no cycle: every use goes back


def reach(edges):
    """All pairs (a, b) with a path of the given edges from a to b."""
    out = set(edges)
    for _ in TITLES:
        out |= {(a, d) for a, b in out for c, d in out if b == c}
    return out


USED = {(d, c) for (c, _), us in SEC_USES.items() for d, _ in us if d != c}
FULL_REACH = reach(USED)
ARROWS = sorted((a, b) for a, b in USED if not any((a, m) in FULL_REACH and (m, b) in FULL_REACH for m in TITLES))
assert ARROWS == [(1, 2), (1, 5), (2, 3), (2, 6), (3, 4), (3, 7), (5, 6), (6, 8), (7, 8), (8, 9), (9, 11), (10, 11),
                  (11, 12)], ARROWS
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows
assert {a for a, b in FULL_REACH if b == 9} == {1, 2, 3, 5, 6, 7, 8}   # the sentence of the caption on Chapter 9


def sections(*parts):
    """The sections named by (chapter, first, last) ranges."""
    return {(c, s) for c, a, b in parts for s in range(a, b + 1)}


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "milestone": sections((1, 2, 2), (8, 2, 3), (9, 2, 5)),
    "one semester": sections((1, 2, 3), (1, 7, 7), (2, 2, 4), (2, 6, 6), (3, 2, 4), (4, 2, 2), (5, 2, 4), (7, 2, 5),
                             (8, 2, 3), (9, 2, 5)),
    "coordinates": sections((1, 2, 2), (1, 4, 4), (1, 7, 7), (2, 2, 7), (3, 2, 6), (4, 2, 8)),
    "finite planes": sections((1, 2, 3), (1, 6, 8), (2, 2, 4), (2, 6, 7), (5, 2, 9), (6, 2, 6)),
    "quadrics and polygons": sections((1, 2, 2), (3, 2, 3), (5, 4, 4), (6, 7, 7), (7, 2, 8), (8, 2, 9)),
    "Coxeter groups and BN-pairs": sections((1, 2, 2), (8, 2, 3), (9, 2, 5), (10, 2, 9), (11, 2, 3), (11, 5, 9)),
    "trees": sections((12, 2, 4), (12, 6, 8)),
}
for name, p in PATHS.items():
    missing = {u for x in p for u in SEC_USES.get(x, [])} - p
    assert not missing, (name, sorted(missing))
SEMESTER = {c for c, _ in PATHS["one semester"]}   # the shaded boxes
assert SEMESTER == {1, 2, 3, 4, 5, 7, 8, 9}

# The layout, in the units of the canvas: (x, y) is the centre of a chapter box. Part I runs along the bottom. Part II
# is above its left half and Part III above its right half, each in two rows, and Part IV runs along the top. Each
# arrow runs straight along a row, or straight up at the abscissa X[arrow] that lies in the widths of both boxes.
W, H = 6.2, 1.7
R0, R1, R2, R3 = 1.25, 4.9, 7.3, 11.0
AT = {1: (3.5, R0), 2: (10.7, R0), 3: (17.9, R0), 4: (25.1, R0),
      5: (3.5, R1), 6: (7.7, R2), 7: (17.9, R1), 8: (17.9, R2), 9: (25.1, R2),
      10: (12.9, R3), 11: (20.1, R3), 12: (27.3, R3)}
X = {(1, 5): 3.5, (5, 6): 5.6, (2, 6): 8.7, (3, 7): 17.9, (7, 8): 17.9, (9, 11): 22.6}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
FRAME = {"I": (0.1, 0.1, 28.5, 3.1), "II": (0.1, 3.5, 11.1, 9.2), "III": (14.5, 3.5, 28.5, 9.2),
         "IV": (9.5, 9.6, 30.7, 12.8)}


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
        assert AT[a][1] == AT[b][1] and ax1 < bx0, (a, b)
        SEG[(a, b)] = ((ax1, AT[a][1]), (bx0, AT[a][1]))
for (a, b), ((x0, y0), (x1, y1)) in SEG.items():   # no arrow meets a box other than its two ends
    seg = (x0, y0, x1, y1)
    assert all(apart(seg, BOX[n], 0.3) for n in BOX if n not in (a, b)), (a, b)
# Each part has its name in a top corner of its frame: LABEL[p] is a generous estimate of the space of the name, and no
# box or arrow meets it.
CORNER = {"I": "right", "II": "left", "III": "left", "IV": "left"}
LABEL = {}
for p, (x0, y0, x1, y1) in FRAME.items():
    LABEL[p] = (x0 + 0.25, y1 - 0.8, x0 + 2.75, y1 - 0.05) if CORNER[p] == "left" else \
        (x1 - 2.75, y1 - 0.8, x1 - 0.25, y1 - 0.05)
    assert all(apart(LABEL[p], b, 0.1) for b in BOX.values()), p
    assert all(apart(LABEL[p], (q0[0], q0[1], q1[0], q1[1]), 0.2) for q0, q1 in SEG.values()), p
for e in SEG:   # no two arrows cross
    for g in SEG:
        if e < g:
            assert set(e) & set(g) or apart(SEG[e][0] + SEG[e][1], SEG[g][0] + SEG[g][1], 0.3), (e, g)

ALT = ("Twelve boxes, one for each chapter of the book, with its number and a short title, in four labelled frames for "
       "the four parts. Chapters 1 to 5 and 7 to 9 are shaded. Part I runs along the bottom, with Chapters 1, 2, 3 and 4 "
       "from left to right and an arrow from each one to the next. Part II is above its left half: Chapter 5 stands above "
       "1 with an arrow up from it, and Chapter 6 is higher, with arrows up from 5 and from 2. Part III is above the right "
       "half: Chapter 7 stands above 3 with an arrow up from it, and Chapter 8 stands above 7, with an arrow up from 7 and "
       "a long arrow from 6 along the row. An arrow goes from 8 to 9. Part IV runs along the top, with Chapters 10, 11 and "
       "12 and arrows from 10 to 11 and from 11 to 12. An arrow goes up from 9 to 11.")


@figure("g25-front-chapter-graph", size=(FULL, 2.4), alt=ALT)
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
    for (x0, y0), (x1, y1) in SEG.values():
        dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
        c.arrow((x0 + g * dx, y0 + g * dy), (x1 - g * dx, y1 - g * dy), width=0.6)
