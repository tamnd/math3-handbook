"""F3, Chapter 4, fig:tfr-mostowski. Left: an extensional well-founded relation R on five points a, ..., e, with an
arrow from y to x when y R x. Right: its Mostowski collapse, the same picture with each point replaced by the set of
the images of its predecessors, and each arrow now meaning membership.

The program computes the collapse pi(x) = {pi(y) : y R x} with frozensets, and checks that pi is injective, that the
image is a transitive set, and that y R x exactly when pi(y) is in pi(x).
"""

from mhb.figlib import FULL, figure, tint

PRED = {"a": [], "b": ["a"], "c": ["b"], "d": ["a", "b"], "e": ["c", "d"]}
PI = {}
for x in "abcde":
    PI[x] = frozenset(PI[y] for y in PRED[x])

Z = frozenset()
ONE = frozenset({Z})
TWO = frozenset({Z, ONE})
assert PI["a"] == Z and PI["b"] == ONE and PI["c"] == frozenset({ONE}) and PI["d"] == TWO
assert PI["e"] == frozenset({frozenset({ONE}), TWO})
assert len(set(PI.values())) == 5
IMG = set(PI.values())
assert all(u in IMG for v in IMG for u in v)
assert all((y in PRED[x]) == (PI[y] in PI[x]) for x in PRED for y in PRED)

P = {"a": (0.9, 0.0), "b": (0.1, 0.8), "c": (0.1, 1.6), "d": (0.9, 1.6), "e": (0.5, 2.4)}
NAME = {"a": "0", "b": "1", "c": r"\{1\}", "d": "2", "e": r"\{\{1\}, 2\}"}

ALT = ("Two panels with the same shape. Left: points a to e, with arrows from a to b, from b to c, from a and b to d, "
       "and from c and d to e. Right, in the accent colour: the same shape with the points named 0, 1, the set {1}, "
       "2 and the set {{1}, 2}, where 0 is the empty set, 1 = {0} and 2 = {0, 1}. Each arrow on the right means "
       "membership.")


def draw(c, names, col):
    for x, ys in PRED.items():
        for y in ys:
            p, q = P[y], P[x]
            d = (q[0] - p[0], q[1] - p[1])
            n = (d[0] ** 2 + d[1] ** 2) ** 0.5
            u = (d[0] / n * 0.12, d[1] / n * 0.12)
            c.arrow((p[0] + u[0], p[1] + u[1]), (q[0] - u[0], q[1] - u[1]), width=0.6, color=col)
    for x, p in P.items():
        c.point(p, names[x], pos="left" if x in "bc" else "right", color=col)


@figure("f3-tfr-mostowski", size=(FULL * 0.75, 2.0), panels=2, alt=ALT)
def mostowski(l, r):
    draw(l, {x: x for x in P}, "ink")
    l.caption = "the relation $R$"
    draw(r, NAME, "accent")
    r.caption = r"the collapse, with $\in$"
