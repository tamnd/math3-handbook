"""G9, Chapter 1, fig:msrd-whitney-arc. Three steps to an arc on which a function of class C^1 can climb.

The unit square Q has the entry (1/4, 0) and the exit (3/4, 0). In Q lie four squares of side 1/3 with the centres
(1/4, 1/4), (1/4, 3/4), (3/4, 3/4), (3/4, 1/4). They are images of Q under similar maps, chosen such that the exit of each
square and the entry of the next one can be joined by lines outside the squares. In the next step each square gets a copy
of the picture. The program checks that the ends of the lines fit, that lines do not enter squares, and that two squares
of step n in one square of step n - 1 have a distance of at least 3^-(n-1)/6.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

IN, OUT = np.array([1 / 4, 0]), np.array([3 / 4, 0])
MAPS = [                                                   # the similar maps x -> M x/3 + v
    (np.array([[0, 1], [1, 0]]), np.array([1 / 12, 1 / 12])),
    (np.eye(2), np.array([1 / 12, 7 / 12])),
    (np.eye(2), np.array([7 / 12, 7 / 12])),
    (np.array([[0, -1], [-1, 0]]), np.array([11 / 12, 5 / 12])),
]
E, H = 1 / 24, 1 / 2
LINES = [
    [(1 / 4, 0), (1 / 4, E), (E, E), (E, 1 / 6), (1 / 12, 1 / 6)],
    [(1 / 12, 1 / 3), (E, 1 / 3), (E, H), (1 / 6, H), (1 / 6, 7 / 12)],
    [(1 / 3, 7 / 12), (1 / 3, H), (2 / 3, H), (2 / 3, 7 / 12)],
    [(5 / 6, 7 / 12), (5 / 6, H), (1 - E, H), (1 - E, 1 / 3), (11 / 12, 1 / 3)],
    [(11 / 12, 1 / 6), (1 - E, 1 / 6), (1 - E, E), (3 / 4, E), (3 / 4, 0)],
]
SQUARE = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], float)


def image(f, p):
    return f[0] @ np.asarray(p, float) / 3 + f[1]


for i, f in enumerate(MAPS):
    assert np.allclose(image(f, IN), LINES[i][-1]) and np.allclose(image(f, OUT), LINES[i + 1][0])
BOX = [np.array([image(f, q) for q in SQUARE]) for f in MAPS]
BOX = [(b.min(axis=0), b.max(axis=0)) for b in BOX]
for line in LINES:
    for p, q in zip(line, line[1:]):
        for t in np.linspace(0, 1, 60):
            z = (1 - t) * np.array(p) + t * np.array(q)
            assert not any(np.all(z > lo + 1e-9) and np.all(z < hi - 1e-9) for lo, hi in BOX)
for (lo, hi), (lo2, hi2) in itertools.combinations(BOX, 2):
    assert max(np.max(lo - hi2), np.max(lo2 - hi)) >= 1 / 6 - 1e-12


def draw(n):
    """The squares of step n and the lines of all steps up to n, in order along the path."""
    if n == 0:
        return [SQUARE], []
    squares, lines = draw(n - 1)
    return ([np.array([image(f, p) for p in s]) for f in MAPS for s in squares],
            [np.array(line) for line in LINES] + [np.array([image(f, p) for p in w]) for f in MAPS for w in lines])


assert [len(draw(n)[0]) for n in (1, 2, 3)] == [4, 16, 64]

ALT = ("Three panels with a large square. In the first there are four smaller squares near its corners, with the numbers 1 to 4 "
       "in the order lower left, upper left, upper right, lower right. A path enters from below, visits them in this order and "
       "leaves below. In the second panel each small square holds a small copy of the first picture, in the third again.")


@figure("g9-msrd-whitney-arc", size=(FULL, 2.3), panels=3, alt=ALT)
def arc(*panels):
    for n, c in zip((1, 2, 3), panels):
        c.view(-0.03, 1.03, -0.03, 1.03)
        squares, lines = draw(n)
        c.polygon([tuple(p) for p in SQUARE], color="muted", width=0.5)
        for s in squares:
            c.region([tuple(p) for p in s], color="series1", k=0.6, edge="series1")
        for w in lines:
            c.path([tuple(p) for p in w], color="series2", width=1.0 if n < 3 else 0.7)
        if n == 1:
            for i, s in enumerate(squares):
                c.label(tuple(s.mean(axis=0)), str(i + 1), pos="center")
