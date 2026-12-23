"""N16, Chapter 12, fig:flr-shares. The share |sB_n + B_n| / |B_n| of the points that one step changes, with + for the
symmetric difference, for the balls of radius n = 0, ..., 12 in four groups.

The numbers for the integers, the plane and the free group come from the formulas, and those of the lamplighter group
from a search. The program tests the formulas with the same search for the radii up to 6.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

INV = {"a": "A", "A": "a", "b": "B", "B": "b"}


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def word(x, y):
    while x and y and INV[x[-1]] == y[0]:
        x, y = x[:-1], y[1:]
    return x + y


def lamp(x, y):
    return (x[0] ^ frozenset(b + x[1] for b in y[0]), x[1] + y[1])


def shares(one, mul, gens, radius):
    """The share for gens[0] for each radius, from a search by the length."""
    length, sphere, out = {one: 0}, [one], []
    for n in range(radius + 1):
        size, leave, new = len(length), 0, []
        for x in sphere:
            for g in gens:
                y = mul(g, x)
                if y not in length:
                    length[y] = n + 1
                    new.append(y)
                if g == gens[0] and length[y] == n + 1:
                    leave += 1
        out.append(Fraction(2 * leave, size))
        sphere = new
    return out


R = 12
LINE = [Fraction(2, 2 * n + 1) for n in range(R + 1)]
PLANE = [Fraction(2 * (2 * n + 1), 2 * n * n + 2 * n + 1) for n in range(R + 1)]
FREE = [Fraction(2)] + [Fraction(2 * 3**n, 2 * 3**n - 1) for n in range(1, R + 1)]
NONE = frozenset()
LAMP = shares((NONE, 0), lamp, [(NONE, 1), (NONE, -1), (frozenset({0}), 0)], R)
assert shares((0, 0), add, [(1, 0), (-1, 0)], 6) == LINE[:7]
assert shares((0, 0), add, [(1, 0), (-1, 0), (0, 1), (0, -1)], 6) == PLANE[:7]
assert shares("", word, ["a", "A", "b", "B"], 6) == FREE[:7]
assert LAMP[:7] == [2, 1, Fraction(4, 5), Fraction(8, 11), Fraction(7, 11), Fraction(13, 21), Fraction(18, 31)]
assert abs(float(LAMP[12]) - 0.5073) < 5e-5

ALT = ("Four rows of dots, joined by lines, over the radius from 0 to 12. All start at the height 2. The dots of the "
       "free group stay close to the height 1. Those of the lamplighter group go down to about 0.51. Those of the "
       "plane and of the line go down to 0.16 and 0.08.")


@figure("n16-flr-shares", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def draw(s):
    s.axes(0, 14.4, 0, 2.1, xlabel="n", ylabel="", xticks=[2, 4, 6, 8, 10, 12],
           xticklabels=["2", "4", "6", "8", "10", "12"], yticks=[0.5, 1, 1.5, 2],
           yticklabels=["0.5", "1", "1.5", "2"], over=0.0)
    rows = [(FREE, "free group", "ink", "solid"), (LAMP, "lamplighter group", "accent", "solid"),
            (PLANE, r"$\mathbb{Z}^2$", "ink", "dashed"), (LINE, r"$\mathbb{Z}$", "muted", "solid")]
    for values, name, color, dash in rows:
        pts = [(n, float(v)) for n, v in enumerate(values)]
        s.polyline(pts, color=color, width=0.8, dash=dash)
        for p in pts:
            s.point(p, color=color, r=1.5)
        up = 0.14 if values is PLANE else 0.05 if values is LINE else 0
        s.text((12.3, pts[-1][1] + up), name, pos="right", size="scriptsize", color=color, gap=3)
