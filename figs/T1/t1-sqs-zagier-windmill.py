"""T1, Chapter 6, fig:sqs-zagier-windmill. Zagier's involution for p = 13, drawn as windmills.

A solution of x^2 + 4yz = 13 in positive integers is a windmill: a square of side x and four arms of size y by z,
of total area 13. There are three: (1, 1, 3), (1, 3, 1) and (3, 1, 1). Zagier's map fixes (1, 1, 3) and swaps the
other two. The program checks the solutions, the map, and that the arms do not overlap the square or each other.
"""

from mhb.figlib import FULL, figure

P = 13
S = [(x, y, z) for x in range(1, 4) for y in range(1, 4) for z in range(1, 4) if x * x + 4 * y * z == P]
assert S == [(1, 1, 3), (1, 3, 1), (3, 1, 1)]


def zagier(x, y, z):
    if x < y - z:
        return (x + 2 * z, z, y - x - z)
    if x < 2 * y:
        return (2 * y - x, y, x - y + z)
    return (x - 2 * y, x - y + z, y)


assert zagier(1, 1, 3) == (1, 1, 3) and zagier(1, 3, 1) == (3, 1, 1) and zagier(3, 1, 1) == (1, 3, 1)


def arms(x, y, z):
    """The four arms, each a rectangle (x0, y0, x1, y1): the top arm and its rotations by quarter turns."""
    top = (-x / 2, x / 2, -x / 2 + y, x / 2 + z)
    out = [top]
    for _ in range(3):
        x0, y0, x1, y1 = out[-1]
        out.append((-y1, x0, -y0, x1))
    return out


def area(r):
    return (r[2] - r[0]) * (r[3] - r[1])


def overlap(r, s):
    return min(r[2], s[2]) - max(r[0], s[0]) > 1e-9 and min(r[3], s[3]) - max(r[1], s[1]) > 1e-9


for x, y, z in S:
    rs = arms(x, y, z) + [(-x / 2, -x / 2, x / 2, x / 2)]
    assert abs(sum(area(r) for r in rs) - P) < 1e-9
    assert not any(overlap(rs[i], rs[j]) for i in range(5) for j in range(i))

ALT = ("Three windmills of area 13. Each has a central orange square of side x and four blue arms of size y by z "
       "turning around it. Left: x = 1, y = 1, z = 3, a small square with four long thin arms; Zagier's map fixes "
       "it. Middle: x = 1, y = 3, z = 1. Right: x = 3, y = 1, z = 1. The map swaps the middle and right windmills.")


@figure("t1-sqs-zagier-windmill", size=(FULL, 1.9), panels=3, alt=ALT)
def mills(*cs):
    for c, (x, y, z) in zip(cs, S):
        c.view(-4.2, 4.2, -4.2, 4.2)
        for x0, y0, x1, y1 in arms(x, y, z):
            c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="series1", k=0.7, edge="series1")
        h = x / 2
        c.region([(-h, -h), (h, -h), (h, h), (-h, h)], color="series2", k=0.55, edge="series2")
        c.caption = rf"$(x, y, z) = ({x}, {y}, {z})$"
