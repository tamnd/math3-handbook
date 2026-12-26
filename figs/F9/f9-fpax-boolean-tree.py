"""F9, Chapter 12, fig:fpax-boolean-tree. Two names over the algebra {0, a, b, 1}, with the values on the edges."""

from mhb.figlib import FULL, figure, tint

A, B, ONE = 1, 2, 3                 # the elements of the algebra as sets of two atoms
EMPTY = ()
CHECK1 = ((EMPTY, ONE),)
SIGMA = ((EMPTY, A),)
TAU = ((EMPTY, ONE), (CHECK1, B))


def sub(s, t):
    v = ONE
    for x, a in s:
        v &= (ONE & ~a) | member(x, t)
    return v


def equal(s, t):
    return sub(s, t) & sub(t, s)


def member(s, t):
    v = 0
    for x, a in t:
        v |= a & equal(s, x)
    return v


assert (equal(SIGMA, EMPTY), equal(SIGMA, CHECK1), member(SIGMA, TAU)) == (B, A, B)

ALT = ("Two trees with values at the edges. The left tree is the name sigma: one edge with the value a goes down to an "
       "empty name. The right tree is the name tau: a left edge with the value 1 goes to an empty name, and a right "
       "edge with the value b goes to the name 1-check, from which an edge with the value 1 goes to an empty name.")


@figure("f9-fpax-boolean-tree", size=(FULL * 0.7, 1.9), alt=ALT)
def tree(c):
    edges = [((0, 2.6), (0, 1.3), "a", "right"), ((5, 2.6), (3.7, 1.3), "1", "left"),
             ((5, 2.6), (6.3, 1.3), "b", "right"), ((6.3, 1.3), (6.3, 0), "1", "right")]
    for p, q, value, side in edges:
        c.segment(p, q, color="ink", width=0.8)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), value, pos=side, size="footnotesize", color="accent", gap=6)
    for p, name in (((0, 2.6), r"\sigma"), ((0, 1.3), r"\emptyset"), ((5, 2.6), r"\tau"), ((3.7, 1.3), r"\emptyset"),
                    ((6.3, 1.3), r"\check{1}"), ((6.3, 0), r"\emptyset")):
        c.circle(p, 0.28, color="ink", width=0.8, fill=tint("accent", 0.9))
        c.label(p, name, pos="center", size="footnotesize")
