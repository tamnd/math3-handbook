"""A3, Chapter 6, fig:alt-rubik-net. The net of the Rubik cube with the 48 moving facelets numbered.

The numbering is the one of the GAP example by Martin Schoenert (refs/gap-rubik): the faces top, left, front, right,
rear and bottom hold the numbers 1-8, 9-16, 17-24, 25-32, 33-40 and 41-48, row by row, without the centres, which do
not move. The net puts the top above the front, the left, front, right and rear in a row, and the bottom below the
front. The program checks that the quarter turn of the top face from the same source, the permutation
(1 3 8 6)(2 5 7 4)(9 33 25 17)(10 34 26 18)(11 35 27 19), turns the top face in the drawing as a rigid square and
moves the top rows of the four side faces along the row, as a turn of the top face must.
"""

from mhb.figlib import FULL, figure, tint

FACES = [("top", 1, (1, 2)), ("left", 9, (0, 1)), ("front", 17, (1, 1)), ("right", 25, (2, 1)),
         ("rear", 33, (3, 1)), ("bottom", 41, (1, 0))]
COLOURS = {"top": "white", "left": tint("series2", 0.6), "front": tint("series1", 0.6),
           "right": tint("series3", 0.6), "rear": tint("series4", 0.6), "bottom": tint("muted", 0.5)}

CELL = {}                                          # facelet number -> (face, row, column)
for name, first, _ in FACES:
    k = first
    for r in range(3):
        for c in range(3):
            if (r, c) == (1, 1):
                continue
            CELL[k] = (name, r, c)
            k += 1
assert sorted(CELL) == list(range(1, 49))

TOP_TURN = [(1, 3, 8, 6), (2, 5, 7, 4), (9, 33, 25, 17), (10, 34, 26, 18), (11, 35, 27, 19)]
for cyc in TOP_TURN[:2]:                           # on the top face: (r, c) -> (c, 2 - r), a quarter turn
    for x, y in zip(cyc, cyc[1:] + cyc[:1]):
        _, r, c = CELL[x]
        assert CELL[y][1:] == (c, 2 - r)
for cyc in TOP_TURN[2:]:                           # on the sides: the top row, same column, to the next face
    faces = [CELL[x][0] for x in cyc]
    assert all(CELL[x][1] == 0 for x in cyc) and len({CELL[x][2] for x in cyc}) == 1
    assert faces == ["left", "rear", "right", "front"]

ALT = ("The net of a cube as a cross: the top face above, the left, front, right and rear faces in a row, and the "
       "bottom face below the front. Each face is a 3 by 3 grid with its centre marked by the name of the face; the "
       "other eight cells are numbered row by row: top 1 to 8, left 9 to 16, front 17 to 24, right 25 to 32, rear 33 "
       "to 40, bottom 41 to 48.")


@figure("a3-alt-rubik-net", size=(FULL * 0.85, 2.5), alt=ALT)
def net(c):
    s = 0.36
    origin = {name: (fx * 3 * s, fy * 3 * s) for name, _, (fx, fy) in FACES}
    for name, _, _ in FACES:
        ox, oy = origin[name]
        for r in range(3):
            for col in range(3):
                x, y = ox + col * s, oy + (2 - r) * s
                c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=COLOURS[name], color="ink",
                          width=0.4)
        c.text((ox + 1.5 * s, oy + 1.5 * s), name, pos="center", size="tiny")
        c.polygon([(ox, oy), (ox + 3 * s, oy), (ox + 3 * s, oy + 3 * s), (ox, oy + 3 * s)], color="ink",
                  width=1.0)
    for k, (name, r, col) in CELL.items():
        ox, oy = origin[name]
        c.label((ox + (col + 0.5) * s, oy + (2.5 - r) * s), str(k), pos="center", size="scriptsize")
