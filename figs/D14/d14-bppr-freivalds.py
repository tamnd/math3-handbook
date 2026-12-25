"""D14, Chapter 5, fig:bppr-freivalds. The vectors of zeros and ones that find an error in a product of 3 x 3 matrices.

The program makes the products of ex:bppr-freivalds and tests all eight vectors for the two wrong matrices.
"""

from itertools import product

from mhb.figlib import FULL, figure

A = ((1, 2, 0), (0, 1, 3), (2, 0, 1))
B = ((1, 0, 2), (3, 1, 0), (0, 4, 1))


def times(a, r):
    return tuple(sum(x * y for x, y in zip(row, r)) for row in a)


AB = tuple(zip(*(times(A, col) for col in zip(*B))))
assert AB == ((7, 2, 2), (3, 13, 3), (2, 4, 5))
LEFT = (AB[0], AB[1], (2, 5, 5))     # one wrong entry
RIGHT = (AB[0], AB[1], (1, 3, 5))    # the errors 1 at the places (3, 1) and (3, 2)
CORNERS = list(product((0, 1), repeat=3))


def finds(c):
    return {r for r in CORNERS if times(A, times(B, r)) != times(c, r)}


assert finds(LEFT) == {r for r in CORNERS if r[1] == 1} and len(finds(LEFT)) == 4
assert finds(RIGHT) == {r for r in CORNERS if r[0] + r[1] > 0} and len(finds(RIGHT)) == 6

ALT = ("Two cubes. The eight corners are the vectors 000 to 111. In the left cube the four corners with the "
       "second entry 1 are filled and the other four are empty. In the right cube only the corners 000 and 001 "
       "are empty, and the other six are filled.")


def at(r):
    return 1.7 * r[0] + 0.75 * r[1], 1.45 * r[2] + 0.5 * r[1]


@figure("d14-bppr-freivalds", size=(FULL, 1.75), panels=2, alt=ALT)
def freivalds(*panels):
    for c, wrong in zip(panels, (LEFT, RIGHT)):
        for r in CORNERS:
            for j in range(3):
                if r[j] == 0:
                    q = r[:j] + (1,) + r[j + 1:]
                    hidden = r[1] == 1 and r[0] == 0 and r[2] == 0 or q == (0, 1, 0)
                    c.segment(at(r), at(q), width=0.6, color="muted", dash="dashed" if hidden else "solid")
        good = finds(wrong)
        for r in CORNERS:
            c.circle(at(r), 0.085, color="accent" if r in good else "ink", width=0.9,
                     fill="accent" if r in good else "white")
            side = "left" if r[0] == 0 else "right"
            c.label(at(r), "".join(map(str, r)), pos=side, size="footnotesize", gap=5)
