"""A10, Chapter 5, fig:exto-splice. The splice of 0 -> C -> Y_0 -> B -> 0 and 0 -> B -> X_0 -> A -> 0.

The program checks the exactness on 0 -> Z/2 -> Z/4 -> Z/2 -> 0 spliced with itself.
"""

from mhb.figlib import FULL, figure

i, p = (lambda x: 2 * x % 4), (lambda e: e % 2)
middle = [i(p(e)) for e in range(4)]
assert {e for e in range(4) if middle[e] == 0} == {i(x) for x in range(2)}
assert set(middle) == {e for e in range(4) if p(e) == 0}

TOP = (("0", 0.0), ("C", 1.0), ("Y_0", 2.1), ("X_0", 4.1), ("A", 5.2), ("0", 6.2))
ALT = ("The upper row is 0, C, Y0, X0, A, 0 with arrows to the right. The group B stands below between Y0 and X0. "
       "Colored arrows go from Y0 to X0, from Y0 down to B and from B up to X0. Grey arrows go from a zero on the "
       "left to B and from B to a zero on the right.")
B = (3.1, -0.95)


def between(p, q, s=0.24):
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + s * u[0], p[1] + s * u[1]), (q[0] - s * u[0], q[1] - s * u[1])


@figure("a10-exto-splice", size=(FULL, 1.7), alt=ALT)
def splice(c):
    for t, x in TOP:
        c.label((x, 0), t, pos="center")
    for (_, x0), (_, x1) in zip(TOP, TOP[1:]):
        on = (x0, x1) == (2.1, 4.1)
        c.arrow(*between((x0, 0), (x1, 0), 0.27), color="accent" if on else "ink", width=1.1 if on else 0.8)
    c.label(B, "B", pos="center", color="accent")
    c.arrow(*between((2.1, 0), B), color="accent", width=1.1)
    c.arrow(*between(B, (4.1, 0)), color="accent", width=1.1)
    for x in (1.9, 4.3):
        c.label((x, B[1]), "0", pos="center", color="muted")
    c.arrow(*between((1.9, B[1]), B), color="muted", width=0.7)
    c.arrow(*between(B, (4.3, B[1])), color="muted", width=0.7)
