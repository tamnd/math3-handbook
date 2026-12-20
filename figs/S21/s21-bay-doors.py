"""S21, Chapter 10, fig:bay-doors (03-bay-causes.md).

The three doors, after you choose door 1. The car is behind door 1, 2 or 3, each with probability 1/3. The host
opens door 2 or 3 at random when the car is behind door 1, door 3 when it is behind door 2, and door 2 when it is
behind door 3. The paths that end in "opens 3" have the probabilities 1/6 and 1/3.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

host = {1: {2: F(1, 2), 3: F(1, 2)}, 2: {3: F(1)}, 3: {2: F(1)}}
paths = {(car, door): F(1, 3) * q for car, d in host.items() for door, q in d.items()}
assert sum(paths.values()) == 1
opens3 = {car: q for (car, door), q in paths.items() if door == 3}
assert opens3 == {1: F(1, 6), 2: F(1, 3)} and opens3[2] / sum(opens3.values()) == F(2, 3)


def fr(q):
    return "1" if q == 1 else rf"\tfrac{{{q.numerator}}}{{{q.denominator}}}"


@figure("s21-bay-doors", size=(FULL * 0.75, 2.4), alt="A tree that grows to the right. From the start, three branches, each marked one third, go to car behind door 1, door 2 and door 3. From car behind door 1, two branches marked one half go to host opens 2 and host opens 3, with the path probabilities one sixth and one sixth. From car behind door 2, a branch marked 1 goes to host opens 3, with one third. From car behind door 3, a branch marked 1 goes to host opens 2, with one third. The two leaves where the host opens door 3 are marked.")
def doors(c):
    root = (0, 0)
    mid = {1: (3, 1.6), 2: (3, 0), 3: (3, -1.6)}
    leaves = [(1, 2, 2.4), (1, 3, 1.2), (2, 3, 0), (3, 2, -1.6)]
    c.point(root)
    for car, p in mid.items():
        c.segment(root, p)
        # each name sits on the side away from its steep branches
        c.point(p, rf"\text{{car }}{car}", pos={1: "above left", 2: "above", 3: "above right"}[car])
        c.label(((root[0] + p[0]) / 2, (root[1] + p[1]) / 2), r"\tfrac{1}{3}",
                pos="above left" if car == 1 else ("above" if car == 2 else "below left"), size="footnotesize")
    for car, door, y in leaves:
        leaf = (6, y)
        hot = door == 3
        c.segment(mid[car], leaf, color="accent" if hot else "ink")
        c.point(leaf, color="accent" if hot else "ink")
        if len(host[car]) > 1:
            c.label(((mid[car][0] + leaf[0]) / 2, (mid[car][1] + leaf[1]) / 2), fr(host[car][door]),
                    pos="above" if door == 2 else "below", size="footnotesize")
        c.label(leaf, rf"\text{{opens }}{door}\text{{: }}" + fr(paths[(car, door)]), pos="right",
                size="footnotesize", color="accent" if hot else "ink")
