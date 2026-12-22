"""A10, Chapter 1, fig:chcx-staircase. The chase in the proof of thm:chcx-acyclic-rows, for p_0 = q_0 = 0 and n = 3.

The cocycle x has the components x^p in C^{p, 3-p}. The chase finds y in C^{2,0} with d_I y = x^3, then y' in C^{1,1}
and y'' in C^{0,2}. The program runs the chase on a double complex of vector spaces over Q with exact rows: the terms
have the bases e_{pq}, with rows made of pairs, and it checks that x = D(y + y' + y'') at the end.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

# C^{p,q} = V_p x W_q with V: Q -> Q^2 -> Q^2 -> Q exact, W: Q -> Q -> Q -> Q with the maps 1, 0, 1
VD = [[[1], [0]], [[0, 1], [0, 0]], [[0, 1]]]
W = [1, 0, 1]
DIM = [1, 2, 2, 1]


def apply_v(p, v):
    return [sum(Fraction(a) * b for a, b in zip(row, v)) for row in VD[p]] if p < 3 else []


def D(x):
    """The total differential of a dict {(p, q): vector}."""
    r = {}
    for (p, q), v in x.items():
        if p < 3:
            t = r.setdefault((p + 1, q), [0] * DIM[p + 1])
            r[p + 1, q] = [a + b for a, b in zip(t, apply_v(p, v))]
        if q < 3:
            t = r.setdefault((p, q + 1), [0] * DIM[p])
            r[p, q + 1] = [a + (-1) ** p * W[q] * b for a, b in zip(t, v)]
    return {k: v for k, v in r.items() if any(v)}


def preimage(p, v):
    """One u with d_I u = v, for v in the kernel, column by column as the rows are made of pairs."""
    if p == 0:
        return [v[0]]
    return [0, v[0]]


x = D({(2, 0): [3, 5], (1, 1): [2, 7], (0, 2): [4]})
assert D(x) == {}
rest, steps = dict(x), []
while rest:
    P = max(p for p, _ in rest)
    v = rest[P, 3 - P]
    assert not any(apply_v(P, v))
    y = preimage(P - 1, v)
    assert apply_v(P - 1, y) == v
    steps.append((P - 1, 3 - P))
    for k, w in D({(P - 1, 3 - P): y}).items():
        rest[k] = [a - b for a, b in zip(rest.get(k, [0] * DIM[k[0]]), w)]
    rest = {k: w for k, w in rest.items() if any(w)}
assert steps == [(2, 0), (1, 1), (0, 2)][:len(steps)] and steps

ALT = ("A staircase of points in a grid with p to the right and q upwards. The components of x stand on the diagonal "
       "from p equal to 0 at the top left to p equal to 3 at the bottom right. Coloured points y stand one step to "
       "the left of each of the last three components. From each y a coloured arrow goes to the right to a component "
       "of x and an arrow goes up to the component before it. The numbers 1, 2 and 3 give the order of the steps.")

DX, DY = 1.45, 0.75


@figure("a10-chcx-staircase", size=(FULL, 3.0), alt=ALT)
def staircase(c):
    at = lambda p, q: (p * DX, q * DY)
    c.arrow((-0.5, -0.45), (3.6 * DX, -0.45), color="muted", width=0.5)
    c.arrow((-0.5, -0.45), (-0.5, 3.6 * DY), color="muted", width=0.5)
    c.label((3.6 * DX + 0.12, -0.45), "p", pos="center", color="muted")
    c.label((-0.5, 3.6 * DY + 0.14), "q", pos="center", color="muted")
    for p in range(4):
        X, Y = at(p, 3 - p)
        c.point((X, Y), f"x^{p}", pos="above right", r=2.4, color="ink")
    for k, (p, q) in enumerate(((2, 0), (1, 1), (0, 2))):
        X, Y = at(p, q)
        c.arrow((X + 0.09, Y), (X + DX - 0.11, Y), color="accent", width=0.8, label="d_I", pos="below", at=0.55)
        c.arrow((X, Y + 0.09), (X, Y + DY - 0.11), color="ink", width=0.6, label=r"\pm d_{II}", pos="left", at=0.5)
        c.point((X, Y), "y" + "'" * k, pos="below left", r=2.4, color="accent")
        c.circle((X + 0.45, Y + 0.24), 0.12, color="accent", width=0.6)
        c.label((X + 0.45, Y + 0.24), str(k + 1), pos="center", color="accent", size="scriptsize")
