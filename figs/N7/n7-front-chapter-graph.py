"""N7, front matter, fig:n7-chapter-graph. The twelve chapters of N7 in their four parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Banach spaces", 2: "Hilbert spaces", 3: "Bounded operators", 4: "Hahn-Banach", 5: "Baire at work",
          6: "Duals of $L^p$", 7: "Weak topologies", 8: "The spectrum", 9: "Compact operators",
          10: "Spectral theorem", 11: "Banach algebras", 12: "Distributions"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6, 7], "III": [8, 9, 10], "IV": [11, 12]}
CORE = {1, 2, 3, 4, 5}
# The chapters that each chapter uses, from the section plans of docs/plan/42_n7.md, Section 3.
USES = {2: [1], 3: [1, 2], 4: [1, 3], 5: [1, 2, 3, 4], 6: [1, 2, 3, 4], 7: [2, 3, 4, 5, 6], 8: [2, 3, 4, 5],
        9: [1, 2, 3, 7, 8], 10: [3, 8, 9], 11: [7, 8], 12: [1, 4, 5]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (4, 5), (4, 6), (5, 7), (5, 8), (5, 12), (6, 7), (7, 9), (7, 11),
                  (8, 9), (8, 11), (9, 10)]
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A whole number in a list stands for a whole
# chapter. A section that the list does not name uses the section before it, and the first section of a chapter
# uses the chapters that the chapter uses.
SECTIONS = {1: 7, 2: 7, 3: 7, 4: 8, 5: 7, 6: 7, 7: 7, 8: 7, 9: 8, 10: 8, 11: 7, 12: 8}
SEC_USES = {
    (7, 1): [2], (7, 2): [(7, 1), 3, 5], (7, 3): [(7, 2), 4, 2], (7, 4): [(7, 2), 3], (7, 5): [(7, 4)],
    (7, 6): [(7, 3), (7, 5), 6], (7, 7): [(7, 3), (7, 5), 4, 3],
    (8, 1): [3], (8, 2): [(8, 1), 2, 3, (4, 3)], (8, 3): [(8, 2), 3, (5, 4)], (8, 4): [(8, 3), (4, 3)],
    (8, 6): [(8, 5), 2], (8, 7): [(8, 3), (8, 4)],
    (9, 1): [3], (9, 2): [(9, 1), (7, 2), 2], (9, 3): [(9, 2), (8, 2)], (9, 4): [(9, 2), 1],
    (9, 5): [(9, 3), (9, 4)], (9, 6): [(9, 5), (8, 3)], (9, 7): [(9, 5), (8, 2)], (9, 8): [(9, 2)],
    (10, 1): [3], (10, 2): [(10, 1), (8, 6), (9, 2)], (10, 4): [(10, 2)], (10, 5): [(10, 4), (9, 2)],
    (10, 6): [(10, 2), (10, 5)], (10, 7): [(10, 2), (9, 5)], (10, 8): [(10, 3), (9, 5)],
    (11, 1): [], (11, 2): [(11, 1), (8, 4), (8, 5)], (11, 3): [(11, 2), (7, 5)], (11, 5): [(11, 4), (8, 2)],
    (11, 6): [(11, 5), (8, 6)],
    (12, 1): [], (12, 2): [(12, 1), 4], (12, 3): [(12, 2), 5], (12, 4): [(12, 3), 1], (12, 8): [(12, 3)],
}


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    us = SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else USES.get(c, []))
    out = set()
    for u in us:
        out |= chapter(u) if isinstance(u, int) else {u}
    return out


# The sections of a chapter use exactly the chapters that the chapter uses.
assert all({u for s in range(1, SECTIONS[c] + 1) for u, _ in sec_uses(c, s)} - {c} == set(USES.get(c, []))
           for c in SECTIONS)


def sections(*parts):
    """The sections named by whole chapters and by (chapter, first, last) ranges."""
    out = set()
    for p in parts:
        out |= chapter(p) if isinstance(p, int) else {(p[0], s) for s in range(p[1], p[2] + 1)}
    return out


# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "core": sections(1, 2, 3, 4, 5),
    "milestone": sections(1, 2, 3, 4, 5, (7, 1, 2), 8, 9, 10),
    "functional calculus": sections(1, 2, 3, 4, 5, (7, 1, 2), 8, 9, 10, (7, 4, 5), 11),
    "Fourier analysis": sections(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12),
    "probability": sections(1, 2, 3, 4, 5, 6, 7, (8, 1, 6), (9, 1, 2), (10, 1, 6)),
    "one semester": sections(1, 2, 3, 4, 5, (7, 1, 2), 8, 9, 10),
    "one semester with project": sections(1, 2, 3, 4, 5, (7, 1, 5), 8, 9, 10),
}
assert all(set().union(*(sec_uses(*x) for x in p)) <= p for p in PATHS.values())

# The layout, in the units of the canvas: (x, y) is the centre of a chapter box. Part III stands on the left, so that
# the arrows from 5 to 8 and from 7 to 9 are short, and the two long arrows from 8 to 11 and from 5 to 12 go round the
# left side of the figure, one inside the other, and cross no arrow.
W, H = 5.4, 1.0
AT = {1: (3.5, 0.8), 2: (9.75, 0.8), 3: (16.0, 0.8), 4: (14.3, 3.6), 5: (11.3, 5.4), 6: (17.3, 5.4), 7: (14.3, 7.2),
      8: (3.0, 3.6), 9: (3.0, 5.4), 10: (3.0, 7.2), 11: (14.3, 10.4), 12: (3.0, 10.4)}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.1, 20.3, 2.3), "II": (8.3, 2.8, 20.3, 8.9), "III": (0.0, 2.8, 6.0, 8.9),
         "IV": (0.0, 9.5, 20.3, 11.9)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p
# The long arrows run in the gaps between the frames and outside them.
LOW, HIGH = (FRAME["I"][3] + FRAME["II"][1]) / 2, (FRAME["II"][3] + FRAME["IV"][1]) / 2
OUT8, OUT5 = -0.5, -1.0
DOWN5 = 9.6   # where the arrow from 5 leaves the bottom of 5, to the left of Chapter 4
assert BOX[5][0] < DOWN5 < BOX[4][0]

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in four labelled "
       "frames for the four parts. The boxes of Chapters 1 to 5, the core, are shaded. Part I runs along the bottom, "
       "with Chapters 1, 2 and 3 from left to right and arrows from 1 to 2 and from 2 to 3. Part II is on the right "
       "above it, with Chapter 4 at the bottom, Chapters 5 and 6 side by side above 4, and Chapter 7 at the top. "
       "Part III is on the left, with Chapters 8, 9 and 10 in a column from bottom to top. Part IV runs along the "
       "top, with Chapter 12 on the left and Chapter 11 on the right. Arrows go up from 3 to 4, from 4 to 5 and to "
       "6, from 5 and 6 to 7, from 7 to 11, from 8 to 9 and from 9 to 10. Arrows go down to the left from 5 to 8 "
       "and from 7 to 9. An arrow from 8 runs up outside the left side of Part III, then right under Part IV, and "
       "up into 11. An arrow from 5 runs down under Part II, left under Part III, up the left edge of the figure "
       "outside the arrow from 8, and into 12.")


@figure("n7-front-chapter-graph", size=(FULL, 3.1), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.35), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        core = n in CORE
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else "white")
        c.text(AT[n], f"{n} {TITLES[n]}")
    g = 0.08
    for a, b in ARROWS:
        (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = BOX[a], BOX[b]
        (ax, ay), (bx, by) = AT[a], AT[b]
        if (a, b) == (8, 11):   # up the left side of Part III, right under Part IV, up into 11
            x = bx0 + 0.6
            c.polyline([(ax0 - g, ay), (OUT8, ay), (OUT8, HIGH), (x, HIGH), (x, by0 - g)], width=0.6, arrow="->")
        elif (a, b) == (5, 12):   # down under Part II, left under Part III, up the left edge, outside 8 to 11
            c.polyline([(DOWN5, ay0 - g), (DOWN5, LOW), (OUT5, LOW), (OUT5, by), (bx0 - g, by)], width=0.6,
                       arrow="->")
        elif (a, b) == (3, 4):   # straight up into the middle of 4
            c.arrow((bx, ay1 + g), (bx, by0 - g), width=0.6)
        elif (a, b) in ((5, 8), (7, 9)):   # down to the left, across the gap between Parts II and III
            c.arrow((ax0 - g, ay - 0.2), (bx1 + g, by + 0.2), width=0.6)
        elif ay == by:   # along a row, left to right
            c.arrow((ax1 + g, ay), (bx0 - g, by), width=0.6)
        elif ax == bx:   # up a column
            c.arrow((ax, ay1 + g), (bx, by0 - g), width=0.6)
        else:   # inside Part II, straight up where the two boxes share their widths
            x = (max(ax0, bx0) + min(ax1, bx1)) / 2
            c.arrow((x, ay1 + g), (x, by0 - g), width=0.6)
