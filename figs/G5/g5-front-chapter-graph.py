"""G5, front matter, fig:g5-chapter-graph. The twelve chapters of G5 in their three parts, and the arrows between the
chapters.

An arrow from one chapter to another says that the second chapter uses the first. The program finds the uses from the
list of chapter prerequisites below, checks that they form no cycle, and draws only the arrows that do not follow from
a chain of others (the transitive reduction). It checks that the drawn arrows give back every use. It also checks the
reading paths of the front matter section by section: each path contains every section that its sections use.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Homotopy", 2: "Fundamental group", 3: "Van Kampen", 4: "Covering spaces", 5: "CW complexes",
          6: "Singular homology", 7: "Excision", 8: "Cellular homology", 9: "Cohomology", 10: "Cup products",
          11: "Poincaré duality", 12: "Lefschetz"}
PARTS = {"I": [1, 2, 3, 4], "II": [5, 6, 7, 8], "III": [9, 10, 11, 12]}
CORE = {1, 2, 3, 4, 6, 7, 8}   # and Sections 5.1 to 5.4
# The chapters that each chapter uses, from the section plans of docs/plan/43_g5.md, Section 3.
USES = {2: [1], 3: [1, 2], 4: [2, 3], 5: [1, 3, 4], 6: [1, 2, 3], 7: [1, 6], 8: [4, 5, 7], 9: [4, 6, 7, 8],
        10: [8, 9], 11: [5, 7, 8, 9, 10], 12: [4, 5, 8, 9, 10]}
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
assert ARROWS == [(1, 2), (2, 3), (3, 4), (3, 6), (4, 5), (5, 8), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11),
                  (10, 12)], ARROWS
assert USED <= reach(ARROWS)   # every use is an arrow or a chain of arrows

# The sections of each chapter, and the sections that a section uses. A whole number in a list stands for a whole
# chapter. A section that the list does not name uses the section before it, and the first section of a chapter
# uses the chapters that the chapter uses. A use of a whole chapter includes its Link section, which no section
# needs, so the uses are too many rather than too few and the closure asserts below stay sound.
SECTIONS = {1: 7, 2: 7, 3: 7, 4: 7, 5: 7, 6: 7, 7: 7, 8: 7, 9: 8, 10: 7, 11: 7, 12: 7}
SEC_USES = {
    # Chapter 7: good pairs in 7.3 need no CW pairs; the finite circle of 1.7 in Mayer-Vietoris.
    (7, 1): [6], (7, 5): [(7, 4), (1, 7)],
    # Chapter 8: cells from 5.2 to 5.4, the lens spaces of 4.4, and the coverings of graphs of 4.6. The closed
    # surfaces of 8.2 and 8.4 are those given by explicit words (3.6, and the cells of 5.2 to 5.4), not the
    # classification of 5.6, so that the core stays closed.
    (8, 1): [7, (5, 2)], (8, 3): [(8, 2), (5, 3)], (8, 4): [(8, 3), (4, 4)], (8, 5): [(8, 4), (4, 6)],
    (8, 6): [(8, 5), (5, 4)],
    # Chapter 9: the dual of Chapters 6 and 7, the cells of Chapter 8, the lifting criterion of 4.3.
    (9, 1): [6], (9, 4): [(9, 3), 7, 8], (9, 6): [(9, 5), (8, 4)], (9, 7): [(9, 6), (4, 3)],
    # Chapter 10: cohomology of 9.4; Tor and the cells of a product in 10.4; the cells of projective spaces in 10.5.
    (10, 1): [(9, 4)], (10, 4): [(10, 3), (9, 5), 8], (10, 5): [(10, 4), (8, 4)],
    # Chapter 11: local homology of 7.6, coefficients of 9.2, closed manifolds of 5.5, cup products of 10.2 and
    # 10.3, cohomology and the universal coefficient theorem of 9.4 and 9.5, the Euler characteristic of 8.5.
    # 11.6 proves the ring of CPn by duality, without 10.5, so that the G6 path stays closed.
    (11, 1): [8], (11, 2): [(11, 1), (7, 6), (9, 2)], (11, 3): [(11, 2), (5, 5)], (11, 4): [(11, 3), (10, 2)],
    (11, 5): [(11, 4), (9, 4)], (11, 6): [(11, 5), (10, 3), (9, 5), (8, 5)], (11, 7): [(11, 6), (8, 2)],
    # Chapter 12: rational coefficients of 9.2, cellular approximation of 8.6, the rings of 10.4 and 10.5, closed
    # manifolds of 5.5 and the free actions of 4.4.
    (12, 1): [8], (12, 2): [(12, 1), (9, 2)], (12, 3): [(12, 2), (8, 6)], (12, 4): [(12, 3), (10, 5)],
    (12, 5): [(12, 4), (10, 4)], (12, 6): [(12, 5), (5, 5), (4, 4)],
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


CORE_SECTIONS = sections(1, 2, 3, 4, (5, 1, 4), 6, 7, 8)
# The reading paths of the front matter contain every section that their sections use.
PATHS = {
    "core": CORE_SECTIONS,
    "milestone": CORE_SECTIONS | sections(5, 9, 10, 11),
    "G17": sections(1, 2, 3, 4, 5),
    "G6": sections(1, 2, 3, 4, 5, 6, 7, 8, (9, 1, 5), (10, 1, 3), 11),
    "G9, G10, G11": sections(*SECTIONS),
    "C30": CORE_SECTIONS | sections(9),
    "one semester": CORE_SECTIONS,
    "one semester with project": CORE_SECTIONS | sections((5, 5, 6)),
}
assert all(set().union(*(sec_uses(*x) for x in p)) <= p for p in PATHS.values())
assert CORE_SECTIONS == sections(*sorted(CORE), (5, 1, 4))   # the core path is the shaded boxes

# The layout, in the units of the canvas: (x, y) is the centre of a chapter box. Part I runs left to right along the
# bottom. Parts II and III each have two rows, and each arrow runs straight along a row or straight up where two
# boxes share part of their widths, so that no arrow crosses another or a box.
W, H = 5.4, 1.0
AT = {1: (3.0, 0.8), 2: (9.0, 0.8), 3: (15.0, 0.8), 4: (21.0, 0.8),
      6: (12.0, 3.6), 5: (18.0, 3.6), 7: (12.0, 5.4), 8: (18.0, 5.4),
      9: (18.0, 8.4), 10: (12.0, 8.4), 11: (9.0, 10.2), 12: (15.0, 10.2)}
BOX = {n: (x - W / 2, y - H / 2, x + W / 2, y + H / 2) for n, (x, y) in AT.items()}
for a in BOX:   # no two boxes overlap
    for b in BOX:
        if a < b:
            p, q = BOX[a], BOX[b]
            assert p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1], (a, b)
FRAME = {"I": (0.0, -0.1, 24.0, 2.3), "II": (8.6, 2.7, 21.6, 6.9), "III": (5.6, 7.5, 21.6, 11.5)}
for p, chs in PARTS.items():   # each part frame holds the boxes of its chapters
    f = FRAME[p]
    assert all(f[0] < BOX[n][0] and BOX[n][2] < f[2] and f[1] < BOX[n][1] and BOX[n][3] < f[3] for n in chs), p
for a, b in ARROWS:   # each arrow is along a row, or goes up where the two boxes share part of their widths
    (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = BOX[a], BOX[b]
    assert ay0 == by0 or max(ax0, bx0) + 0.5 < min(ax1, bx1), (a, b)

ALT = ("Twelve small boxes, one for each chapter of the book, with its number and a short title, in three labelled "
       "frames for the three parts. Chapters 1 to 4 and 6 to 8 are shaded, and Chapter 5 is shaded more lightly. Part "
       "I runs along the bottom, with Chapters 1, 2, 3 and 4 from left to right and arrows from 1 to 2, from 2 to 3 "
       "and from 3 to 4. Part II is above it, in two rows. In the lower row Chapter 6 stands above Chapter 3 and "
       "Chapter 5 above Chapter 4, with arrows up from 3 to 6 and from 4 to 5. In the upper row Chapter 7 stands above"
       " 6 and Chapter 8 above 5, with arrows up from 6 to 7 and from 5 to 8, and an arrow from 7 to 8. Part III is at"
       " the top, in two rows. Chapter 9 stands above 8, with an arrow up from 8, and Chapter 10 is to its left, with "
       "an arrow from 9 to 10. Above them Chapters 11 and 12 stand side by side, with arrows up from 10 to each of "
       "them.")


@figure("g5-front-chapter-graph", size=(FULL, 3.0), alt=ALT)
def chapter_graph(c):
    for p, (x0, y0, x1, y1) in FRAME.items():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="muted", width=0.5, fill="white")
        c.text((x0 + 0.2, y1 - 0.35), f"Part {p}", pos="right", color="accent")
    for n, (x0, y0, x1, y1) in BOX.items():
        core = n in CORE
        part_core = n == 5
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if core or part_core else "ink", width=0.6,
                       fill=tint("accent", 0.88) if core else tint("accent", 0.95) if part_core else "white")
        c.text(AT[n], f"{n} {TITLES[n]}")
    g = 0.08
    for a, b in ARROWS:
        (ax0, ay0, ax1, ay1), (bx0, by0, bx1, by1) = BOX[a], BOX[b]
        (ax, ay), (bx, by) = AT[a], AT[b]
        if ay == by:   # along a row
            if ax < bx:
                c.arrow((ax1 + g, ay), (bx0 - g, by), width=0.6)
            else:
                c.arrow((ax0 - g, ay), (bx1 + g, by), width=0.6)
        else:   # straight up where the two boxes share their widths
            x = (max(ax0, bx0) + min(ax1, bx1)) / 2
            c.arrow((x, ay1 + g), (x, by0 - g), width=0.6)
