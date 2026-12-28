"""A15, Chapter 8, fig:pslq-orders. The 7, 6 and 4 choices for the columns of a matrix in GL_3(2)."""

from itertools import product

from mhb.figlib import FULL, figure

VEC = list(product((0, 1), repeat=3))
COLUMNS = [(1, 0, 0), (0, 1, 0)]


def span(vs):
    out = {(0, 0, 0)}
    for v in vs:
        out |= {tuple((a + b) % 2 for a, b in zip(u, v)) for u in out}
    return out


FREE = [[v for v in VEC if v not in span(COLUMNS[:k])] for k in range(3)]
assert [len(f) for f in FREE] == [7, 6, 4]
ALT = ("Three cubes side by side. Left: the corner 0 is an empty dot, the other seven corners are filled. Middle: the corners 0 and e1 are empty dots, six are filled. "
       "Right: the four corners 0, e1, e2 and e1 + e2 of the lower face are empty dots, the four corners of the upper face are filled. In each cube the corners 0, e1, e2 and e3 have labels. Below the cubes are the numbers 7, 6 and 4.")


def flat(v):
    return (1.5 * v[0] + 0.7 * v[1], 1.5 * v[2] + 0.5 * v[1])


@figure("a15-pslq-orders", size=(FULL, 1.95), alt=ALT)
def orders(c):
    for k, free in enumerate(FREE):
        def at(v, k=k):
            return (flat(v)[0] + 3.7 * k, flat(v)[1])
        for u in VEC:
            for v in VEC:
                if u < v and sum(a != b for a, b in zip(u, v)) == 1:
                    hidden = (0, 1, 0) in (u, v)
                    c.segment(at(u), at(v), color="muted", width=0.7, dash="dashed" if hidden else "solid")
        for v in VEC:
            if v in free:
                c.point(at(v), r=3.2, color="accent")
            else:
                c.point(at(v), r=3.2, color="ink", hollow=True)
        c.label(at((0, 0, 0)), "0", pos="below", size="small", gap=5.0)
        c.label(at((1, 0, 0)), "e_1", pos="below", size="small", gap=5.0)
        c.label(at((0, 1, 0)), "e_2", pos="above right", size="small", gap=4.0)
        c.label(at((0, 0, 1)), "e_3", pos="left", size="small", gap=5.0)
        c.label((1.1 + 3.7 * k, -0.95), str(len(free)), pos="center", color="accent")
