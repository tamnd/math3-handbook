"""C7, Chapter 9, fig:subm-greedy. The two ways of the greedy algorithm to the two corners of a base polytope.

The function on two elements has the values f(1) = 3, f(2) = 2, f(12) = 4. The program computes both greedy vectors."""

from mhb.figlib import figure, tint

F = {0: 0, 1: 3, 2: 2, 3: 4}
assert F[1] + F[2] >= F[3] + F[0]


def way(order):
    x, S, stops = [0, 0], 0, [(0, 0)]
    for e in order:
        x[e] = F[S | 1 << e] - F[S]
        S |= 1 << e
        stops.append(tuple(x))
    return stops


ONE, TWO = way((0, 1)), way((1, 0))
assert ONE == [(0, 0), (3, 0), (3, 1)] and TWO == [(0, 0), (0, 2), (2, 2)]
for x in (ONE[-1], TWO[-1]):
    assert x[0] <= F[1] and x[1] <= F[2] and sum(x) == F[3]

ALT = ("Coordinate axes with the region of the points that satisfy x_1 at most 3, x_2 at most 2 and x_1 + x_2 at most 4. A solid way goes "
       "from (0, 0) to the right to (3, 0) and then up to the corner (3, 1). A dashed way goes from (0, 0) up to (0, 2) and then to the right "
       "to the corner (2, 2). The thick segment between the two corners is the base polytope.")


@figure("c7-subm-greedy", size=(3.7, 2.35), alt=ALT)
def greedy(c):
    c.view(-0.75, 4.3, -0.65, 2.95)
    c.polygon([(-0.6, -0.5), (3, -0.5), (3, 1), (2, 2), (-0.6, 2)], fill=tint("ink", 0.92), color=None)
    c.axes(-0.6, 4.0, -0.5, 2.7, xlabel="x_1", ylabel="x_2", xticks=[1, 2, 3], yticks=[1, 2])
    c.segment((3, 1), (2, 2), color="accent", width=2.6)
    c.arrow((0, 0), (3, 0), color="ink", width=1.4)
    c.arrow((3, 0), (3, 1), color="ink", width=1.4)
    c.arrow((0, 0), (0, 2), color="ink", width=1.4, dash="dashed")
    c.arrow((0, 2), (2, 2), color="ink", width=1.4, dash="dashed")
    c.point((3, 1), "(3,1)", pos="right", color="accent", size="footnotesize")
    c.point((2, 2), "(2,2)", pos="above", color="accent", size="footnotesize")
    c.label((2.55, 1.55), "B(f)", pos="above right", color="accent", size="footnotesize")
    c.label((1.4, 1.0), "P(f)", pos="center", size="footnotesize")
