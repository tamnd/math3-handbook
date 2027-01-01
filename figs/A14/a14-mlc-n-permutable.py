"""A14, Chapter 8, fig:mlc-n-permutable. The proof of (<=) in thm:mlc-hagemann-mitschke for n = 4: the upper path
a_0, ..., a_4 alternates theta and phi, and b_i = p_i(a_{i-1}, a_i, a_{i+1}) gives a lower path that alternates phi
and theta. Checked in the group Z/12 with theta = mod 4, phi = mod 3 and the terms p_0 = x, p_1 = x - y + z,
p_2 = p_3 = p_4 = z: for every path a_0, ..., a_4 from 0, b_0 = a_0, b_4 = a_4, and b_i rho_i b_{i+1}."""

from itertools import product

from mhb.figlib import figure

N = 12


def theta(a, b):
    return (a - b) % 4 == 0


def phi(a, b):
    return (a - b) % 3 == 0


P = [lambda x, y, z: x, lambda x, y, z: (x - y + z) % N] + [lambda x, y, z: z] * 3
assert all(P[i](x, x, y) == P[i + 1](x, y, y) for i in range(4) for x in range(N) for y in range(N))
assert P[0](0, 1, 2) == 0 and P[4](0, 1, 2) == 2

count = 0
for a1, a2, a3, a4 in product(range(N), repeat=4):
    a = [0, a1, a2, a3, a4]
    if not (theta(a[0], a[1]) and phi(a[1], a[2]) and theta(a[2], a[3]) and phi(a[3], a[4])):
        continue
    count += 1
    ext = [a[0]] + a + [a[4]]
    b = [P[i](ext[i], ext[i + 1], ext[i + 2]) for i in range(5)]
    assert b[0] == a[0] and b[4] == a[4]
    assert all((phi if i % 2 == 0 else theta)(b[i], b[i + 1]) for i in range(4))
assert count > 0

ALT = ("Two zigzag paths between the same end points a0 = b0 on the left and a4 = b4 on the right. The upper path "
       "goes through a1, a2 and a3, with steps marked theta, phi, theta, phi. The lower path goes through b1, b2 and "
       "b3, each below the a with the same index, with steps marked phi, theta, phi, theta.")


@figure("a14-mlc-n-permutable", size=(5.2, 1.6), alt=ALT)
def n_permutable(c):
    up = [(0, 0), (1.2, 0.6), (2.4, 0.6), (3.6, 0.6), (4.8, 0)]
    lo = [(0, 0), (1.2, -0.6), (2.4, -0.6), (3.6, -0.6), (4.8, 0)]
    for i in range(4):
        th, ph = (r"\theta", "series1"), (r"\varphi", "series2")
        su, sl = (th, ph) if i % 2 == 0 else (ph, th)
        c.segment(up[i], up[i + 1], color=su[1], width=1.0)
        c.segment(lo[i], lo[i + 1], color=sl[1], width=1.0, dash="dashed")
        mu = ((up[i][0] + up[i + 1][0]) / 2, (up[i][1] + up[i + 1][1]) / 2)
        ml = ((lo[i][0] + lo[i + 1][0]) / 2, (lo[i][1] + lo[i + 1][1]) / 2)
        c.label(mu, su[0], pos="above", size="scriptsize")
        c.label(ml, sl[0], pos="below", size="scriptsize")
    c.point(up[0], label="a_0 = b_0", pos="left", r=1.8)
    c.point(up[4], label="a_4 = b_4", pos="right", r=1.8)
    for i in range(1, 4):
        c.point(up[i], label=f"a_{i}", pos="above", r=1.8)
        c.point(lo[i], label=f"b_{i}", pos="below", r=1.8)
