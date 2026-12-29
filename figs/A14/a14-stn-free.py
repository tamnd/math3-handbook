"""A14, Chapter 3, fig:stn-free. The four points s of the Cantor cube 2^{x, y}, written s(x)s(y), with the generator
e(x) = {s : s(x) = 1} as the right column and e(y) = {s : s(y) = 1} as the top row. Checked: the points are placed at
(s(x), s(y)), so e(x) is the column x = 1 and e(y) the row y = 1; the four atoms e(x)^i cap e(y)^j are the four
one-point sets; and the 16 subsets are the unions of atoms."""

from itertools import product

from mhb.figlib import figure

PTS = {(sx, sy): f"{sx}{sy}" for sx, sy in product((0, 1), repeat=2)}
EX = {p for p in PTS if p[0] == 1}
EY = {p for p in PTS if p[1] == 1}
ATOMS = [{p for p in PTS if (p in EX) == i and (p in EY) == j} for i in (1, 0) for j in (1, 0)]
assert all(len(a) == 1 for a in ATOMS) and len({frozenset(a) for a in ATOMS}) == 4

ALT = ("Four dots in a square, labelled 00 at the bottom left, 10 at the bottom right, 01 at the top left and 11 at "
       "the top right. A coloured box around the right column is labelled e(x); a dashed box around the top row is "
       "labelled e(y).")


@figure("a14-stn-free", size=(2.6, 2.1), alt=ALT)
def free(c):
    c.rounded_rect(1.35, -0.35, 2.35, 1.95, 0.15, color="accent", width=0.6)
    c.rounded_rect(-0.45, 1.05, 2.45, 1.85, 0.15, color="ink", width=0.5, dash="dashed")
    for (sx, sy), name in PTS.items():
        c.point((0.1 + 1.75 * sx, 1.45 * sy), name, pos="below", size="scriptsize")
    c.label((1.85, -0.35), "e(x)", pos="below", size="scriptsize", color="accent")
    c.label((-0.45, 1.45), "e(y)", pos="left", size="scriptsize")
