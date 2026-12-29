"""D13, Chapter 1, fig:dlw-levels. The numbers 1 to 10 ordered by divisibility, each in the row of its height h(x),
with a box at the left that shows the height. Checked: the heights computed from the order, the levels of
eq:dlw-four-antichains, the lines are the cover relations, no two lines cross, and the chain 1, 2, 4, 8 meets each
level once."""

from mhb.figlib import figure, tint

N = 10
LESS = {(x, y) for x in range(1, N + 1) for y in range(1, N + 1) if x != y and y % x == 0}
COVER = {(x, y) for x, y in LESS if not any((x, z) in LESS and (z, y) in LESS for z in range(1, N + 1))}


def h(x):
    """The number of elements of a longest chain with the greatest element x."""
    return 1 + max((h(z) for z in range(1, N + 1) if (z, x) in LESS), default=0)


LEVELS = {k: sorted(x for x in range(1, N + 1) if h(x) == k) for k in range(1, 5)}
assert LEVELS == {1: [1], 2: [2, 3, 5, 7], 3: [4, 6, 9, 10], 4: [8]}
CHAIN = [1, 2, 4, 8]
assert [h(x) for x in CHAIN] == [1, 2, 3, 4]

AT = {1: (1.5, 0), 5: (0, 1), 2: (1, 1), 3: (2, 1), 7: (3, 1), 10: (0, 2), 4: (1, 2), 6: (2, 2), 9: (3, 2),
      8: (1, 3)}
assert all(AT[x][1] == h(x) - 1 for x in AT)


def crosses(a, b, c, d):
    """Whether the segments ab and cd cross at a point inside both."""
    def o(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0


E = sorted(COVER)
assert not any(crosses(AT[e[0]], AT[e[1]], AT[f[0]], AT[f[1]]) for e in E for f in E if e < f)
CHAIN_EDGES = {(CHAIN[i], CHAIN[i + 1]) for i in range(3)}
assert CHAIN_EDGES <= COVER

ALT = ("The numbers 1 to 10 as dots in four rows, with lines for the cover relations. A small box at the left of "
       "each row holds its height: 1 for the bottom row with the number 1, 2 for the row 5, 2, 3, 7, 3 for the row "
       "10, 4, 6, 9, and 4 for the top row with 8. The chain 1, 2, 4, 8 goes up with thick lines in color and "
       "meets each row once.")


@figure("d13-dlw-levels", size=(3.7, 2.5), aspect="equal", alt=ALT)
def levels(c):
    for k in LEVELS:
        y = k - 1
        c.rounded_rect(-1.25, y - 0.22, -0.75, y + 0.22, 0.06, color="muted", width=0.5, fill=tint("accent", 0.88))
        c.text((-1.0, y), str(k), size="footnotesize")
        c.segment((-0.6, y), (3.4, y), color="light", width=0.4, dash="dotted")
    for x, y in E:
        if (x, y) in CHAIN_EDGES:
            c.segment(AT[x], AT[y], color="accent", width=1.6)
        else:
            c.segment(AT[x], AT[y], color="ink", width=0.6)
    for x, p in AT.items():
        c.point(p, label=str(x), pos="left" if x in (2, 5, 10) else "right", r=2.2,
                color="accent" if x in CHAIN else "ink", lcolor="ink", halo=True)
