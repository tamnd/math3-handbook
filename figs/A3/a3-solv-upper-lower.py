"""A3, Chapter 10, fig:solv-upper-lower. Lower and upper central series side by side.

The program builds two groups of order 16 as permutation groups: the dihedral group D_8 on 8 points, and
Z/2 x D_4 on 2 + 4 points. For each it computes the lower central series by gamma_{i+1} = <[x, y] : x in gamma_i,
y in G> and the upper central series by Z_{i+1} = {x : [x, y] in Z_i for all y}. For D_8 both series have orders
16, 4, 2, 1 and 1, 2, 4, 16 and use the same subgroups. For Z/2 x D_4 the lower series is 16, 2, 1 and the upper
series is 1, 4, 16: both have length 2, but Z_1 has order 4 while gamma_2 has order 2.
"""

import math

from mhb.figlib import FULL, figure


def mul(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def comm(a, b):
    return mul(mul(a, b), mul(inv(a), inv(b)))


def closure(gens, n):
    e = tuple(range(n))
    s, todo = {e}, [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul(x, g)
            if y not in s:
                s.add(y)
                todo.append(y)
    return s


def lower(g, n):
    out = [g]
    while True:
        h = closure({comm(x, y) for x in out[-1] for y in g}, n)
        if h == out[-1]:
            return out
        out.append(h)


def upper(g, n):
    out = [{tuple(range(n))}]
    while True:
        z = {x for x in g if all(comm(x, y) in out[-1] for y in g)}
        if z == out[-1]:
            return out
        out.append(z)


def dihedral(m, shift=0, n=None):
    n = n or m + shift
    r = tuple(list(range(shift)) + [shift + (i + 1) % m for i in range(m)] + list(range(m + shift, n)))
    s = tuple(list(range(shift)) + [shift + (-i) % m for i in range(m)] + list(range(m + shift, n)))
    return r, s


D8 = closure(dihedral(8), 8)
assert len(D8) == 16
L1, U1 = lower(D8, 8), upper(D8, 8)
assert [len(h) for h in L1] == [16, 4, 2, 1]
assert [len(h) for h in U1] == [1, 2, 4, 16]
assert all(L1[i] == U1[3 - i] for i in range(4))

t = (1, 0, 2, 3, 4, 5)                  # the swap of the two points of Z/2
r4, s4 = dihedral(4, shift=2, n=6)
G2 = closure([t, r4, s4], 6)
assert len(G2) == 16
L2, U2 = lower(G2, 6), upper(G2, 6)
assert [len(h) for h in L2] == [16, 2, 1]
assert [len(h) for h in U2] == [1, 4, 16]

ALT = ("Two panels plot subgroup orders on a doubling scale from 1 to 16. Left, D_8: the lower central series "
       "16, 4, 2, 1 and the upper central series 1, 2, 4, 16 meet at the same subgroups at every height. Right, "
       "Z/2 x D_4: the lower series is 16, 2, 1 and the upper series is 1, 4, 16. Both have length 2, but at the "
       "middle step the lower term has order 2 and the upper term has order 4.")


def chain(c, xs, orders, color, name):
    pts = [(xs, math.log2(n) * 0.7) for n in orders]
    c.path(pts, color=color, width=1.0)
    for p, n in zip(pts, orders):
        c.point(p, color=color, r=1.8)
    c.label((xs, 3.0), name, pos="above", size="footnotesize", color=color)


def panel(c, lo, up, title):
    for k in range(5):
        y = 0.7 * k
        c.segment((-0.3, y), (1.9, y), color="light", width=0.4)
        c.label((-0.3, y), str(2 ** k), pos="left", size="scriptsize")
    chain(c, 0.3, [len(h) for h in lo], "series1", r"\gamma_i")
    chain(c, 1.3, [len(h) for h in up], "series2", r"Z_i")
    for i, h in enumerate(lo):
        c.label((0.3, math.log2(len(h)) * 0.7), r"\gamma_{%d}" % (i + 1), pos="left", size="scriptsize", gap=3)
    for i, h in enumerate(up):
        c.label((1.3, math.log2(len(h)) * 0.7), r"Z_{%d}" % i, pos="right", size="scriptsize", gap=3)
    c.label((0.8, -0.35), title, pos="below", size="footnotesize")


@figure("a3-solv-upper-lower", size=(FULL, 3.4), panels=2, alt=ALT)
def series(*cs):
    panel(cs[0], L1, U1, r"D_8")
    panel(cs[1], L2, U2, r"\mathbb{Z}/2 \times D_4")
