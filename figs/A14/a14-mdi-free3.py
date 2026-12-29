"""A14, Chapter 2, fig:mdi-free3. The free distributive lattice on three generators as the 18 monotone Boolean
functions of three variables other than the constants. Checked: the monotone functions are found by a test of all 256
Boolean functions of three variables (20 of them, 18 not constant); each label is evaluated as an expression and
names a different one of the 18; the rows hold the functions with 1 to 7 points of value 1 (1, 3, 3, 4, 3, 3, 1 of
them); the lines are the covers of the order at each point; the median has both forms of the text; the order inside
each row gives 6 crossings, the fewest that a search over all orders found; and no line passes through a label other
than its two ends."""

import math
from itertools import product

from mhb.figlib import figure

PTS = list(product((0, 1), repeat=3))


def le(u, v):
    return all(a <= b for a, b in zip(u, v))


MONO = [f for f in product((0, 1), repeat=8) if all(f[i] <= f[j] for i in range(8) for j in range(8)
                                                       if le(PTS[i], PTS[j]))]
assert len(MONO) == 20
FD = [f for f in MONO if 0 < sum(f) < 8]
assert len(FD) == 18

EXPR = {
    "xyz": lambda x, y, z: x & y & z,
    "xy": lambda x, y, z: x & y, "xz": lambda x, y, z: x & z, "yz": lambda x, y, z: y & z,
    r"x(y \vee z)": lambda x, y, z: x & (y | z), r"y(x \vee z)": lambda x, y, z: y & (x | z),
    r"z(x \vee y)": lambda x, y, z: z & (x | y),
    "x": lambda x, y, z: x, "y": lambda x, y, z: y, "z": lambda x, y, z: z,
    "m": lambda x, y, z: (x & y) | (y & z) | (z & x),
    r"x \vee yz": lambda x, y, z: x | (y & z), r"y \vee xz": lambda x, y, z: y | (x & z),
    r"z \vee xy": lambda x, y, z: z | (x & y),
    r"x \vee y": lambda x, y, z: x | y, r"x \vee z": lambda x, y, z: x | z, r"y \vee z": lambda x, y, z: y | z,
    r"x \vee y \vee z": lambda x, y, z: x | y | z,
}
TABLE = {name: tuple(f(*p) for p in PTS) for name, f in EXPR.items()}
assert sorted(TABLE.values()) == sorted(FD)
assert TABLE["m"] == tuple((x | y) & (y | z) & (z | x) for x, y, z in PTS)
ROWS = [[n for n in EXPR if sum(TABLE[n]) == k] for k in range(1, 8)]
assert [len(r) for r in ROWS] == [1, 3, 3, 4, 3, 3, 1]


def below(f, g):
    return f != g and all(a <= b for a, b in zip(TABLE[f], TABLE[g]))


COVERS = [(f, g) for f in EXPR for g in EXPR if below(f, g) and not any(below(f, h) and below(h, g) for h in EXPR)]
assert all(sum(TABLE[g]) == sum(TABLE[f]) + 1 for f, g in COVERS)


def places(rows):
    at = {}
    for k, row in enumerate(rows):
        w = 1.55
        for i, n in enumerate(row):
            at[n] = ((i - (len(row) - 1) / 2) * w, 0.62 * k)
    return at


def crossings(at):
    def cross(p1, p2, q1, q2):
        def orient(a, b, c):
            return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return (orient(p1, p2, q1) * orient(p1, p2, q2) < 0) and (orient(q1, q2, p1) * orient(q1, q2, p2) < 0)
    return sum(cross(at[a], at[b], at[c], at[d]) for i, (a, b) in enumerate(COVERS) for (c, d) in COVERS[i + 1:])


# The order inside the rows. A search over all orders of the five middle rows (31104 of them) found no layout with
# fewer than 6 crossings; this one has 6.
BEST = [ROWS[0], ["xy", "xz", "yz"], [r"x(y \vee z)", r"y(x \vee z)", r"z(x \vee y)"], ["x", "y", "m", "z"],
        [r"x \vee yz", r"y \vee xz", r"z \vee xy"], [r"x \vee y", r"x \vee z", r"y \vee z"], ROWS[6]]
assert [sorted(r) for r in BEST] == [sorted(r) for r in ROWS] and crossings(places(BEST)) == 6
AT = places(BEST)


def dist(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    t = max(0.0, min(1.0, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(px - ax - t * (bx - ax), py - ay - t * (by - ay))


assert all(dist(AT[d], AT[a], AT[b]) > 0.2 for a, b in COVERS for d in AT if d not in (a, b))

ALT = ("The 18 elements of the free distributive lattice on x, y, z in seven rows, joined by lines for the covers. "
       "From the bottom: xyz; then xy, xz, yz; then x(y join z), y(x join z), z(x join y); then x, y, z and the median m; "
       "then x join yz, y join xz, z join xy; then x join y, x join z, y join z; and x join y join z at the top.")


@figure("a14-mdi-free3", size=(4.6, 3.6), alt=ALT)
def free3(c):
    for a, b in COVERS:
        c.segment(AT[a], AT[b], color="ink", width=0.5)
    for name, p in AT.items():
        c.label(p, name, pos="center", size="scriptsize", color="accent" if name == "m" else "ink", halo=True)
