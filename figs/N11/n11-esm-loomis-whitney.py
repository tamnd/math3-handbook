"""N11, Chapter 2, fig:esm-loomis-whitney. Four unit cubes and their three shadows.

The body is the union of the cubes with the lowest corners (0,0,0), (1,0,0), (0,1,0), (0,0,1). The program counts the
squares of each shadow and checks |E|^2 <= |E_1| |E_2| |E_3|, that is 16 <= 27.
"""

from mhb.figlib import WIDE, figure

CUBES = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
SHADOWS = [sorted({c[:i] + c[i + 1:] for c in CUBES}) for i in range(3)]
assert [len(s) for s in SHADOWS] == [3, 3, 3]
assert len(CUBES) ** 2 == 16 <= len(SHADOWS[0]) * len(SHADOWS[1]) * len(SHADOWS[2]) == 27

GAP = 1.7
END = 2.4


def square(axis, height, corner):
    """The unit square with the lowest corner `corner` in the plane x_axis = height."""
    a, b = corner
    pts = [(a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1)]
    return [p[:axis] + (height,) + p[axis:] for p in pts]


ALT = ("A body of four cubes in space: one in the corner and one more in each of the three directions. Behind it are two "
       "walls, and below it is a floor. On each of them the shadow of the body is an L made of three squares.")


@figure("n11-esm-loomis-whitney", size=(WIDE * 0.94, 3.0), view=(38.0, 26.0), target=(0.5, 0.5, 0.3), alt=ALT)
def draw(c):
    for axis in range(3):
        wall = [(-GAP, -GAP), (END, -GAP), (END, END), (-GAP, END)]
        c.polygon3([p[:axis] + (-GAP,) + p[axis:] for p in wall], fill="ink", k=0.96, opacity=1, edge="muted", width=0.4)
        for s in SHADOWS[axis]:
            c.polygon3(square(axis, -GAP + 0.01, s), fill="ink", k=0.72, opacity=1, edge="muted", width=0.4)
    for cube in CUBES:
        for axis in range(3):
            beyond = tuple(v + (i == axis) for i, v in enumerate(cube))
            if beyond not in CUBES:
                face = square(axis, cube[axis] + 1, cube[:axis] + cube[axis + 1:])
                c.polygon3(face, fill="accent", k=(0.45, 0.62, 0.8)[axis], opacity=1, edge="ink", width=0.8)
    c.label((-GAP, END, 1.6), "E_1", pos="right", size="footnotesize", gap=2)
    c.label((END, -GAP, 1.6), "E_2", pos="left", size="footnotesize", gap=2)
    c.label((END, 1.2, -GAP), "E_3", pos="below", size="footnotesize", gap=3)
    c.label((0.5, 0.5, 2), "E", pos="above", color="accent", gap=5)
