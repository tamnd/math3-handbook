"""C7, Chapter 2, fig:pldy-facets. A triangle, its facets, and two superfluous rows.

The triangle is x >= 0, x1 + x2 <= 2. The program checks how many corners each row touches: two for the three
facets, one for x1 <= 2 and none for x1 + 2 x2 <= 5. It checks that the last two rows are nonnegative combinations of
the first three, with a right side that is not larger."""

from mhb.figlib import figure, tint

V = [(0, 0), (2, 0), (0, 2)]
ROWS = {"x1": ((-1, 0), 0), "x2": ((0, -1), 0), "sum": ((1, 1), 2), "right": ((1, 0), 2), "far": ((1, 2), 5)}


def tight(name):
    a, b = ROWS[name]
    assert all(a[0] * x + a[1] * y <= b for x, y in V)
    return [v for v in V if a[0] * v[0] + a[1] * v[1] == b]


assert [len(tight(k)) for k in ("x1", "x2", "sum")] == [2, 2, 2]
assert tight("right") == [(2, 0)] and tight("far") == []
for name, y in (("right", (0, 1, 1)), ("far", (1, 0, 2))):
    rows = [ROWS[k] for k in ("x1", "x2", "sum")]
    assert tuple(sum(m * r[0][j] for m, r in zip(y, rows)) for j in (0, 1)) == ROWS[name][0]
    assert sum(m * r[1] for m, r in zip(y, rows)) <= ROWS[name][1]

ALT = ("A triangle with the corners (0, 0), (2, 0) and (0, 2) on coordinate axes. A vertical dashed line x_1 = 2 "
       "touches it only at the corner (2, 0). A slanted dotted line x_1 + 2x_2 = 5 passes above it and does not touch "
       "it.")


@figure("c7-pldy-facets", size=(3.6, 2.6), alt=ALT)
def facets(c):
    c.view(-0.5, 4.1, -0.45, 3.0)
    c.axes(0, 3.7, 0, 2.8, xlabel="x_1", ylabel="x_2", xticks=[1, 2, 3], yticks=[1, 2])
    c.polygon(V, fill=tint("accent", 0.88), color="ink", width=1.3)
    c.segment((2, -0.2), (2, 2.4), color="accent", width=1.1, dash="dashed")
    c.segment((0, 2.5), (3.6, 0.7), color="accent", width=1.1, dash="dotted")
    c.label((2.06, 2.2), "x_1 = 2", pos="right", color="accent", size="footnotesize")
    c.label((2.75, 1.2), "x_1 + 2x_2 = 5", pos="above right", color="accent", size="footnotesize")
    c.label((0.95, 0.95), "x_1 + x_2 = 2", pos="below left", size="footnotesize")
    c.point((2, 0), color="accent")
