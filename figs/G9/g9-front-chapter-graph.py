"""G9, front matter, fig:g9-chapter-graph. The eleven chapters of G9 in their four parts, with one square for each
section, and five of the reading paths.

The program has the list of the sections that each section uses. It finds the uses between chapters from this list, and
checks that no section uses a later one. A square is filled when its section is in the path. The program checks that
each path of the text contains every section that its sections use, also for the three paths that the figure leaves out.
A section uses another one when a definition, a theorem or a proof needs it. An example or a remark that only points to
another section does not count.
"""

from mhb.figlib import FULL, figure, tint

TITLES = {1: "Sard's theorem", 2: "Transversality", 3: "Counts modulo 2", 4: "Counts with signs", 5: "Tubes, isotopy",
          6: "Morse theory", 7: "Handles", 8: "Cobordism", 9: "h-Cobordism", 10: "Exotic spheres", 11: "Immersions"}
PARTS = {"I": [1, 2], "II": [3, 4], "III": [5, 6, 7, 8], "IV": [9, 10, 11]}

# The sections of each chapter, and the sections that a section uses. A section that the list does not name uses the
# section before it.
SECTIONS = {1: 8, 2: 9, 3: 7, 4: 9, 5: 9, 6: 9, 7: 9, 8: 7, 9: 9, 10: 8, 11: 9}
SEC_USES = {
    (1, 4): [(1, 3), (1, 2)], (1, 5): [(1, 1)], (1, 6): [(1, 1)], (1, 8): [(1, 6)],
    (2, 2): [(2, 1), (1, 6)], (2, 3): [(2, 1), (1, 7)], (2, 4): [(2, 3), (2, 2)],
    (2, 6): [(2, 4), (2, 3), (2, 2), (1, 7)], (2, 7): [(2, 6), (2, 4), (2, 3), (2, 2)], (2, 9): [(2, 6), (2, 2)],
    (3, 2): [(3, 1), (2, 4), (2, 2)], (3, 4): [(3, 2), (2, 3)], (3, 5): [(3, 2), (2, 5)],
    (3, 6): [(3, 5), (3, 3), (3, 2)], (3, 7): [(3, 5)],
    (4, 2): [(4, 1), (2, 2)], (4, 3): [(4, 2), (3, 2), (2, 4)], (4, 4): [(4, 3), (2, 5)], (4, 5): [(4, 3)],
    (4, 6): [(4, 3), (2, 3), (1, 7)], (4, 7): [(4, 6), (4, 5), (4, 4)], (4, 8): [(4, 4), (4, 3)],
    (4, 9): [(4, 8), (4, 5)],
    (5, 1): [(2, 3)], (5, 2): [(5, 1), (2, 3), (1, 7)], (5, 3): [(5, 1)], (5, 4): [(5, 3), (5, 2)],
    (5, 5): [(5, 4), (5, 3)], (5, 6): [(5, 5), (5, 3), (4, 4), (2, 5)], (5, 7): [(5, 5)],
    (5, 8): [(5, 5), (5, 2), (2, 2)], (5, 9): [(5, 3), (5, 2)],
    (6, 3): [(6, 2), (5, 5), (1, 7), (1, 6), (1, 2)], (6, 4): [(6, 3), (6, 2), (5, 5)], (6, 5): [(6, 4), (6, 2)],
    (6, 8): [(6, 6), (6, 5)], (6, 9): [(6, 6)],
    (7, 1): [(6, 5)], (7, 2): [(7, 1), (6, 4), (5, 7), (5, 6), (5, 5), (5, 3), (4, 8), (4, 4), (2, 5)],
    (7, 3): [(7, 2), (6, 5), (6, 4), (6, 3)], (7, 4): [(7, 3), (5, 6), (5, 3), (2, 6), (2, 4)],
    (7, 5): [(7, 4), (4, 3)], (7, 6): [(7, 5), (7, 2), (2, 5)], (7, 7): [(7, 6), (7, 4), (5, 6)],
    (7, 8): [(7, 6), (7, 5), (7, 4), (4, 8), (4, 6)], (7, 9): [(7, 8), (7, 6), (7, 5)],
    (8, 1): [(7, 5)], (8, 2): [(8, 1), (7, 8), (7, 7), (7, 5), (5, 6), (5, 5), (4, 2)],
    (8, 3): [(8, 2), (7, 8), (7, 3), (2, 5)],
    (8, 4): [(8, 2), (7, 8), (7, 4), (7, 2), (5, 8), (5, 4), (4, 8), (4, 7), (4, 6), (4, 4), (2, 5), (2, 4)],
    (8, 5): [(8, 4), (5, 2), (2, 5), (2, 4)], (8, 6): [(8, 2), (7, 5)], (8, 7): [(8, 6), (8, 5)],
    (9, 2): [(9, 1), (7, 5)], (9, 3): [(9, 2), (7, 6), (7, 3), (6, 4)],
    (9, 4): [(9, 2), (5, 3), (5, 2), (4, 3), (2, 5)], (9, 5): [(9, 4), (9, 3), (7, 6), (7, 5), (7, 4)],
    (9, 6): [(9, 5), (7, 6)], (9, 7): [(9, 6), (6, 4), (5, 6)], (9, 9): [(9, 6)],
    (10, 1): [(9, 7), (8, 6), (7, 7), (6, 4)], (10, 2): [(10, 1), (4, 6)], (10, 3): [(10, 2), (9, 7), (6, 4)],
    (10, 4): [(10, 3), (8, 6), (7, 5), (5, 5)], (10, 5): [(10, 4), (9, 7), (7, 8), (7, 5), (5, 7), (4, 7), (4, 6)],
    (10, 6): [(10, 4), (10, 1), (9, 7), (7, 7), (5, 6)], (10, 7): [(10, 6), (10, 5)], (10, 8): [(10, 7), (10, 4)],
    (11, 3): [(11, 2), (2, 7)], (11, 6): [(11, 5), (11, 3), (2, 6)], (11, 9): [(11, 7), (11, 5)],
}


def chapter(c):
    return {(c, s) for s in range(1, SECTIONS[c] + 1)}


def sec_uses(c, s):
    return set(SEC_USES.get((c, s), [(c, s - 1)] if s > 1 else []))


assert all(u < x and u in chapter(u[0]) for c in SECTIONS for x in chapter(c) for u in sec_uses(*x))   # no cycle
USES = {c: sorted({u for x in chapter(c) for u, _ in sec_uses(*x)} - {c}) for c in SECTIONS}
# The list of docs/plan/70_g9.md, Section 4.
assert USES == {1: [], 2: [1], 3: [2], 4: [1, 2, 3], 5: [1, 2, 4], 6: [1, 5], 7: [2, 4, 5, 6], 8: [2, 4, 5, 7],
                9: [2, 4, 5, 6, 7], 10: [4, 5, 6, 7, 8, 9], 11: [2]}


def sections(*items):
    """A path: whole chapters, and (chapter, first section, last section)."""
    out = set()
    for x in items:
        out |= chapter(x) if isinstance(x, int) else {(x[0], s) for s in range(x[1], x[2] + 1)}
    return out


START = [(1, 1, 1), (1, 6, 7)]
MILESTONE = [*START, (1, 2, 2), (2, 1, 6), (3, 1, 2), (4, 1, 4), (4, 8, 8), (5, 1, 7), (6, 1, 5), (7, 1, 6), (9, 1, 7)]
PATHS = {
    "Milestone": sections(*MILESTONE),
    "Spheres": sections(*MILESTONE, (4, 5, 7), (7, 7, 8), (8, 1, 2), (8, 6, 6), 10),
    "To G28": sections(1, 2, (3, 1, 2), 4, 5, 6, 7, 8, 9, 10),
    "h-principle": sections(*START, (2, 1, 4), (2, 6, 7), 11),
    "One semester": sections((1, 1, 4), (1, 6, 7), (2, 1, 6), (3, 1, 6), (4, 1, 8), (5, 1, 7), (6, 1, 7), (7, 1, 7)),
}
IN_TEXT = {
    "To G18": sections(*START, (1, 2, 2), 2, (3, 1, 2), (4, 1, 4), (4, 6, 6), (4, 8, 8), 5, 6, 7),
    "To G29": sections(1, 2, (5, 1, 5), (5, 8, 8), 6),
    "To G36": sections(1, 2, (3, 1, 2), (4, 1, 8), (5, 1, 7), 6, (7, 1, 6)),
}
for name, path in (PATHS | IN_TEXT).items():
    missing = set().union(*(sec_uses(*x) for x in path)) - path
    assert not missing, (name, missing)
assert len(PATHS["Milestone"]) == 42 and len(PATHS["h-principle"]) == 18

# The layout, in the units of the canvas. Chapter 1 is at the top. The part names stand at the left, then the
# chapter numbers and titles, and then one column of squares for each path.
ROW = 1.15                                    # the distance from one row to the next
SIDE, STEP = 0.38, 0.44                       # the side of a square, and the distance from one square to the next
COLUMN = 9 * STEP + 0.6
LEFT = {name: 11.95 + i * COLUMN for i, name in enumerate(PATHS)}   # the left end of the squares of a path
RIGHT = LEFT["One semester"] + COLUMN + 0.3
assert max(SECTIONS.values()) == 9 and SIDE < STEP


def row(c):
    return ROW * (12 - c)


ALT = ("A table with eleven rows, one for each chapter of the book, with its number and a short title. Shaded bands "
       "join the rows of each of the four parts: Chapters 1 and 2, 3 and 4, 5 to 8, and 9 to 11. At the right are five "
       "columns with the names Milestone, Spheres, To G28, h-principle and One semester. In each column a row has one "
       "small square for each section of the chapter, from 7 to 9 squares, and a square is filled when the reading "
       "path contains the section. The milestone fills squares 1, 2, 6 and 7 of Chapter 1, the first 6 of Chapter 2, "
       "the first 2 of Chapter 3, squares 1 to 4 and 8 of Chapter 4, the first 7 of Chapter 5, the first 5 of Chapter 6, "
       "the first 6 of Chapter 7 and the first 7 of Chapter 9. The path to exotic spheres adds squares 5 to 7 of "
       "Chapter 4, squares 7 and 8 of Chapter 7, squares 1, 2 and 6 of Chapter 8 and all of Chapter 10. The path to "
       "G28 fills all squares except those of Chapter 11 and the last 5 of Chapter 3. The path of the "
       "h-principle fills squares of Chapters 1 and 2, and all of Chapter 11. The course fills most squares of "
       "Chapters 1 to 7.")


@figure("g9-front-chapter-graph", size=(FULL, 2.3), alt=ALT)
def chapter_graph(c):
    for p, chs in PARTS.items():
        c.rounded_rect(0.0, row(chs[-1]) - 0.5, RIGHT, row(chs[0]) + 0.5, 0.2, color="muted", width=0.4,
                       fill=tint("accent", 0.94))
        c.text((0.15, (row(chs[0]) + row(chs[-1])) / 2), f"Part {p}", pos="right", color="accent")
    for n, title in TITLES.items():
        c.text((4.7, row(n)), str(n), pos="left")
        c.text((4.75, row(n)), title, pos="right")
    for name, x0 in LEFT.items():
        c.text((x0 + 4 * STEP + SIDE / 2, row(0) + 0.05), name, color="accent")
        for n, count in SECTIONS.items():
            for s in range(1, count + 1):
                x, y = x0 + (s - 1) * STEP, row(n)
                c.polygon([(x, y - SIDE / 2), (x + SIDE, y - SIDE / 2), (x + SIDE, y + SIDE / 2), (x, y + SIDE / 2)],
                          fill="accent" if (n, s) in PATHS[name] else "white", color="accent", width=0.4)
