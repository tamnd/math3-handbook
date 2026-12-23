"""G13, front matter, fig:g13-chapter-graph. The twelve chapters of G13 in their four parts, with one square for each
section, and the four reading paths.

The program has the list of the sections that each section uses. It finds the uses between chapters from this list, and
checks that no section uses a later one. It also checks that each chapter uses the one before it, so an arrow diagram of
the chapters would be one chain, and the figure shows the reading paths instead. A square is filled when its section is
in the path. The program checks that each path contains every section that its sections use.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Ringed spaces", 2: "The spectrum", 3: "Schemes", 4: "Fibre products", 5: "Properties",
          6: "Proper morphisms", 7: "Proj", 8: "Modules", 9: "Line bundles", 10: "Smoothness", 11: "Flatness",
          12: "Points as functors"}
PARTS = {"I": [1, 2, 3], "II": [4, 5, 6, 7], "III": [8, 9], "IV": [10, 11, 12]}

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it. Section 10.11 is the only Link section, and no section names it.
SECTIONS = {1: 9, 2: 8, 3: 9, 4: 9, 5: 9, 6: 9, 7: 9, 8: 10, 9: 10, 10: 12, 11: 10, 12: 9}
SEC_USES = {
    (1, 4): [(1, 2)], (1, 5): [(1, 4)], (1, 7): [(1, 6), (1, 3)], (1, 8): [(1, 6)], (1, 9): [(1, 2)],
    (2, 1): [], (2, 2): [(2, 1), (1, 8)], (2, 3): [(2, 2), (1, 2), (1, 6)], (2, 4): [(2, 3), (1, 6), (1, 8)],
    (2, 5): [(2, 3), (1, 1)], (2, 6): [(2, 5), (2, 4), (2, 3), (1, 7)], (2, 7): [(2, 5), (2, 4), (2, 2)],
    (2, 8): [(2, 3)],
    (3, 1): [(2, 4), (1, 7)], (3, 2): [(3, 1), (2, 4), (2, 6), (1, 7)], (3, 3): [(3, 2), (2, 2), (2, 4)],
    (3, 4): [(3, 2), (3, 1), (1, 7)], (3, 5): [(3, 4), (3, 3)], (3, 6): [(3, 3), (3, 2)],
    (3, 7): [(3, 6), (1, 8), (2, 3), (2, 4)], (3, 8): [(3, 6), (3, 4), (3, 3), (1, 5)], (3, 9): [(3, 5)],
    (4, 1): [(2, 2)], (4, 2): [(4, 1), (3, 3), (3, 2)], (4, 3): [(4, 2), (3, 4), (2, 4)],
    (4, 4): [(4, 3), (2, 7), (3, 3)], (4, 6): [(4, 3), (3, 7), (2, 5)], (4, 7): [(4, 6), (3, 6)],
    (4, 8): [(4, 5), (4, 4), (3, 6)], (4, 9): [(4, 4), (4, 1)],
    (5, 1): [(4, 4)], (5, 2): [(5, 1), (4, 5), (3, 7), (3, 6)], (5, 3): [(5, 2), (4, 4), (3, 6), (2, 2)],
    (5, 4): [(5, 3), (4, 4), (4, 6)], (5, 5): [(5, 3), (3, 3)], (5, 6): [(5, 5), (5, 3), (4, 4), (3, 6)],
    (5, 7): [(5, 4), (5, 3), (4, 5)], (5, 8): [(5, 4), (3, 6), (3, 4)], (5, 9): [(5, 4), (5, 3), (4, 6)],
    (6, 1): [(3, 4), (3, 3)], (6, 2): [(6, 1), (5, 2), (4, 6), (4, 2), (3, 8)], (6, 3): [(6, 2), (4, 7), (4, 6)],
    (6, 4): [(5, 2), (3, 3)], (6, 5): [(6, 4), (6, 3), (6, 2)], (6, 6): [(6, 3), (6, 2), (5, 4), (5, 3), (4, 8)],
    (6, 7): [(6, 6), (6, 5), (6, 4)], (6, 8): [(6, 7), (6, 3), (5, 8), (5, 6)], (6, 9): [(6, 7)],
    (7, 1): [(6, 7), (3, 5)], (7, 2): [(7, 1), (3, 4), (2, 3)], (7, 3): [(7, 2), (4, 6)],
    (7, 4): [(7, 3), (7, 2), (4, 5)], (7, 5): [(7, 4), (7, 2), (6, 7)], (7, 6): [(7, 5), (6, 6), (5, 2), (4, 6)],
    (7, 7): [(7, 6), (7, 4), (7, 3)], (7, 8): [(7, 7), (7, 6)], (7, 9): [(7, 3)],
    (8, 1): [(2, 2)], (8, 2): [(1, 6), (1, 5), (1, 4)], (8, 3): [(8, 2), (2, 4), (2, 3)], (8, 4): [(8, 3), (3, 2)],
    (8, 5): [(8, 4), (5, 2), (3, 7), (3, 6)], (8, 6): [(8, 5), (5, 2), (4, 6)], (8, 7): [(8, 5), (8, 1), (3, 6)],
    (8, 8): [(8, 5), (8, 2), (7, 3), (7, 2)], (8, 9): [(8, 8), (7, 6)], (8, 10): [(8, 7)],
    (9, 1): [(8, 4), (8, 2)], (9, 2): [(9, 1), (8, 5), (8, 2)], (9, 3): [(5, 8), (3, 6)],
    (9, 4): [(9, 3), (7, 2), (5, 6)], (9, 5): [(9, 4), (9, 2), (8, 6)], (9, 6): [(9, 5), (9, 4), (9, 3)],
    (9, 7): [(9, 5), (8, 8), (4, 6), (3, 5)], (9, 8): [(9, 7), (8, 9), (7, 6)], (9, 9): [(9, 5), (8, 6), (7, 7), (4, 7)],
    (9, 10): [(9, 6), (9, 5), (6, 8)],
    (10, 1): [(4, 4), (2, 6)], (10, 5): [(10, 3), (8, 8), (8, 6), (8, 5), (7, 2), (6, 2)],
    (10, 6): [(10, 5), (5, 3), (4, 5)], (10, 7): [(10, 6), (10, 4), (5, 5), (4, 8), (3, 6)],
    (10, 8): [(10, 6), (10, 4)], (10, 9): [(10, 8), (10, 6)], (10, 10): [(10, 7), (10, 5), (9, 5), (9, 2), (8, 8)],
    (10, 11): [(10, 8)], (10, 12): [(10, 7), (10, 6)],
    (11, 1): [(7, 7), (4, 4)], (11, 2): [(8, 4), (4, 5), (3, 6)], (11, 3): [(11, 2), (11, 1), (5, 6)],
    (11, 4): [(11, 2), (5, 3)], (11, 5): [(11, 4), (11, 3), (10, 8), (10, 7), (10, 6)],
    (11, 6): [(11, 2), (7, 3), (4, 7)], (11, 7): [(11, 6), (11, 1), (8, 9)], (11, 8): [(11, 2), (8, 4)],
    (11, 9): [(11, 8), (4, 8)], (11, 10): [(11, 7), (11, 6)],
    (12, 1): [(4, 1)], (12, 2): [(12, 1), (4, 2), (3, 5)], (12, 3): [(12, 2), (4, 6), (3, 4)],
    (12, 4): [(12, 3), (10, 6), (9, 7), (8, 6), (7, 6), (6, 7)], (12, 5): [(12, 4), (12, 2), (10, 1), (2, 6)],
    (12, 6): [(12, 5), (12, 2), (10, 6)], (12, 7): [(12, 3), (11, 9), (11, 7), (9, 6)], (12, 8): [(12, 6), (12, 4)],
}
LINKS = {(10, 11)}
assert not any(x in LINKS for us in SEC_USES.values() for x in us)   # no section names the Link section
assert (10, 12) in SEC_USES   # so Section 10.12 does not take Section 10.11 as the section before it


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


assert all(u < x and u in chapter(u[0]) for c in SECTIONS for x in chapter(c) for u in sec_uses(*x))   # no cycle
USES = {c: sorted({u for x in chapter(c) for u, _ in sec_uses(*x)} - {c}) for c in SECTIONS}
# The list of docs/plan/61_g13.md, Section 4.
assert USES == {1: [], 2: [1], 3: [1, 2], 4: [2, 3], 5: [2, 3, 4], 6: [3, 4, 5], 7: [2, 3, 4, 5, 6],
                8: [1, 2, 3, 4, 5, 7], 9: [3, 4, 5, 6, 7, 8], 10: [2, 3, 4, 5, 6, 7, 8, 9], 11: [3, 4, 5, 7, 8, 10],
                12: [2, 3, 4, 6, 7, 8, 9, 10, 11]}
assert all(c - 1 in USES[c] for c in SECTIONS if c > 1)   # each chapter uses the one before it


def sections(*items):
    """A path: whole chapters, and (chapter, first section, last section)."""
    out = set()
    for x in items:
        out |= chapter(x) if isinstance(x, int) else {(x[0], s) for s in range(x[1], x[2] + 1)}
    return out


PATHS = {
    "Milestone": sections(1, 2, 3, 4, (5, 1, 4), (6, 1, 7), (7, 1, 6)),
    "To G14": sections(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11),
    "To X6": sections(1, 2, 3, 4, (8, 2, 4), (11, 2, 2), (11, 8, 8), (12, 1, 3)),
    "One semester": sections(1, 2, 3, 4, 5, 6, 7, (8, 1, 7), (9, 1, 5)),
}
for name, path in PATHS.items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)
assert len(PATHS["Milestone"]) == 52 and len(PATHS["To X6"]) == 43

# The layout, in the units of the canvas. Chapter 1 is at the top. The part names stand at the left, then the
# chapter numbers and titles, and then one column of squares for each path.
ROW = 1.15                                    # the distance from one row to the next
SIDE, STEP = 0.38, 0.44                       # the side of a square, and the distance from one square to the next
COLUMN = 12 * STEP + 0.6
LEFT = {name: 11.95 + i * COLUMN for i, name in enumerate(PATHS)}   # the left end of the squares of a path
RIGHT = LEFT["One semester"] + COLUMN - 0.4
assert max(SECTIONS.values()) == 12 and SIDE < STEP


def row(c):
    return ROW * (13 - c)


ALT = ("A table with twelve rows, one for each chapter of the book, with its number and a short title. Shaded bands "
       "join the rows of each of the four parts: Chapters 1 to 3, 4 to 7, 8 and 9, and 10 to 12. At the right are four "
       "columns with the names Milestone, To G14, To X6 and One semester. In each column a row has one small square "
       "for each section of the chapter, from 8 to 12 squares, and a square is filled when the reading path contains "
       "the section. For the milestone, all squares of Chapters 1 to 4 are filled, the first 4 of Chapter 5, the "
       "first 7 of Chapter 6 and the first 6 of Chapter 7. For G14, all squares of Chapters 1 to 11 are filled. For "
       "X6, all squares of Chapters 1 to 4 are filled, squares 2 to 4 of Chapter 8, squares 2 and 8 of Chapter 11 "
       "and squares 1 to 3 of Chapter 12. For one semester, all squares of Chapters 1 to 7 are filled, the first 7 "
       "of Chapter 8 and the first 5 of Chapter 9.")


@figure("g13-front-chapter-graph", size=(FULL, 2.45), alt=ALT)
def chapter_graph(c):
    for p, chs in PARTS.items():
        c.rounded_rect(0.0, row(chs[-1]) - 0.5, RIGHT, row(chs[0]) + 0.5, 0.2, color="muted", width=0.4,
                       fill=tint("accent", 0.94))
        c.text((0.15, (row(chs[0]) + row(chs[-1])) / 2), f"Part {p}", pos="right", color="accent")
    for n, title in TITLES.items():
        c.text((4.7, row(n)), str(n), pos="left")
        c.text((4.75, row(n)), title, pos="right")
    for name, x0 in LEFT.items():
        c.text((x0 - 0.15, row(0) + 0.05), name, pos="right", color="accent")
        for n, count in SECTIONS.items():
            for s in range(1, count + 1):
                x, y = x0 + (s - 1) * STEP, row(n)
                c.polygon([(x, y - SIDE / 2), (x + SIDE, y - SIDE / 2), (x + SIDE, y + SIDE / 2), (x, y + SIDE / 2)],
                          fill="accent" if (n, s) in PATHS[name] else "white", color="accent", width=0.4)
