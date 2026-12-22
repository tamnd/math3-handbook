"""A10, Chapter 13, fig:tdrf-tilting. A part of the derived category of the row 3 -> 2 -> 1.

The program keeps the class of an object in K_0 as its dimensions at the vertices 1, 2, 3. It checks that in each
square and half square of neighbors the outer classes add up to the inner ones. It also finds the values of the
functor RHom(T, -) at the classes and compares them with the five modules over the second algebra.
"""

from mhb.figlib import FULL, figure

PLACE = {"P_1": (0, 0), "P_2": (1, 1), "P_3": (2, 2), "[2,2]": (2, 0), "[2,3]": (3, 1), "[3,3]": (4, 0),
         "P_1[1]": (4, 2), "P_2[1]": (5, 1), "[2,2][1]": (6, 2), "P_3[1]": (6, 0)}
CLASS = {"P_1": (1, 0, 0), "P_2": (1, 1, 0), "P_3": (1, 1, 1), "[2,2]": (0, 1, 0), "[2,3]": (0, 1, 1),
         "[3,3]": (0, 0, 1), "P_1[1]": (-1, 0, 0), "P_2[1]": (-1, -1, 0), "[2,2][1]": (0, -1, 0),
         "P_3[1]": (-1, -1, -1)}
OBJECT = {p: n for n, p in PLACE.items()}
for (x, y), name in OBJECT.items():
    if (x + 2, y) in OBJECT:
        inner = [OBJECT[(x + 1, z)] for z in (y - 1, y + 1) if (x + 1, z) in OBJECT]
        outer = CLASS[name], CLASS[OBJECT[(x + 2, y)]]
        assert [sum(t) for t in zip(*outer)] == [sum(t) for t in zip(*(CLASS[n] for n in inner))]
MODULES = [n for n in PLACE if min(CLASS[n]) >= 0]
assert len(MODULES) == 6


def image(d):
    """The Euler numbers of RHom(T, X) at a, b, c, by the resolution of S_3."""
    return d[0], d[2], d[2] - d[1]


RINGS = ["P_1", "[2,3]", "P_3", "[3,3]", "[2,2][1]"]
assert sorted(image(CLASS[n]) for n in RINGS) == [(0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 1, 0)]
assert min(image(CLASS["P_2"])) < 0 < max(image(CLASS["P_2"]))        # P_2 goes to no module in one degree

ALT = ("A strip of ten dots in three rows, with arrows up and down to the right between neighbors. The lower row has "
       "P_1, [2,2], [3,3] and P_3[1]. The middle row has P_2, [2,3] and P_2[1]. The upper row has P_3, P_1[1] and "
       "[2,2][1]. The six dots P_1, P_2, P_3, [2,2], [2,3] and [3,3] are in a shaded triangle. The dots P_1, P_3, "
       "[2,3], [3,3] and [2,2][1] have rings.")
W, H = 1.75, 1.1


def at(name):
    x, y = PLACE[name]
    return W * x, H * y


@figure("a10-tdrf-tilting", size=(FULL, 1.9), alt=ALT)
def tilting(c):
    c.region([(-0.95, -0.62), (4 * W + 0.95, -0.62), (4 * W + 0.55, 0.35), (2 * W + 0.45, 2 * H + 0.65),
              (2 * W - 0.45, 2 * H + 0.65), (-0.55, 0.35)], color="accent", k=0.86)
    for a, (x, y) in PLACE.items():
        for b, (s, t) in PLACE.items():
            if s == x + 1 and abs(t - y) == 1:
                (x0, y0), (x1, y1) = at(a), at(b)
                c.arrow((x0 + 0.13 * (x1 - x0), y0 + 0.13 * (y1 - y0)), (x1 - 0.13 * (x1 - x0), y1 - 0.13 * (y1 - y0)),
                        color="muted", width=0.8)
    for y in (0, 2):
        for x in (-0.55, 6 * W + 0.55):
            if (x < 0) == (y == 2):
                continue
            c.label((x + (0.45 if x > 0 else -0.75), H), r"\cdots", pos="center", color="muted")
    for name in PLACE:
        x, y = PLACE[name]
        c.point(at(name), name, pos="above" if y == 2 else "below", r=2.1, size="small", gap=6)
        if name in RINGS:
            c.circle(at(name), 0.15, color="accent", width=1.2)
