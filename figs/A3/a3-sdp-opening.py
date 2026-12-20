"""A3, Chapter 7, fig:sdp-opening. Cayley graphs of Z/3 x Z/2 and of S_3 = Z/3 by Z/2.

Both groups have an element a of order 3 and an element b of order 2 that generate them. An arrow joins x to xa, and a
dashed line joins x and xb. The powers of a sit on the inner triangle and the elements a^k b on the outer one. In
Z/3 x Z/2 we have (a^k b) a = a^(k+1) b, so the outer arrows turn the same way as the inner ones. In S_3, with a = (1 2 3)
and b = (1 2), we have (a^k b) a = a^(k-1) b, so the outer arrows turn the other way. The program computes the edges from
the products.
"""

import math

from mhb.figlib import FULL, figure


def zmul(x, y):
    return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 2)


def pmul(p, q):
    return tuple(p[q[i]] for i in range(3))        # first q, then p


def pname(p):
    if p == (0, 1, 2):
        return "e"
    seen, out = set(), ""
    for i in range(3):
        if i in seen or p[i] == i:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(str(j + 1))
            j = p[j]
        out += "(" + r"\,".join(c) + ")"
    return out


def zname(x):
    return f"({x[0]},{x[1]})"


GROUPS = [
    ((0, 0), (1, 0), (0, 1), zmul, zname),
    ((0, 1, 2), (1, 2, 0), (1, 0, 2), pmul, pname),
]


def layout(e, a, b, mul):
    inner = [e, a, mul(a, a)]
    outer = [mul(x, b) for x in inner]
    assert len(set(inner + outer)) == 6
    pos = {}
    for k in range(3):
        t = math.radians(90 + 120 * k)
        pos[inner[k]] = (0.95 * math.cos(t), 0.95 * math.sin(t))
        pos[outer[k]] = (2.0 * math.cos(t), 2.0 * math.sin(t))
    return pos


def shrink(p, q, d=0.2):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    return (p[0] + d * dx / L, p[1] + d * dy / L), (q[0] - d * dx / L, q[1] - d * dy / L)


# The outer triangle turns with the inner one in the direct product and against it in S_3.
for e, a, b, mul, _ in GROUPS:
    turn = mul(mul(b, a), b)                       # b a b, which is a or a^-1
    assert turn == (a if mul == zmul else mul(a, a))

ALT = ("Two graphs with six vertices each: an inner triangle with arrows turning counterclockwise, an outer triangle, "
       "and three dashed spokes. On the left, for Z/3 x Z/2, the outer arrows also turn counterclockwise. On the right, "
       "for S_3, the outer arrows turn clockwise.")


@figure("a3-sdp-opening", size=(FULL, 2.4), panels=2, alt=ALT)
def opening(*panels):
    caps = [r"$\mathbb{Z}/3 \times \mathbb{Z}/2$: the triangles turn the same way",
            r"$S_3$: the outer triangle turns the other way"]
    for c, (e, a, b, mul, name), cap in zip(panels, GROUPS, caps):
        pos = layout(e, a, b, mul)
        for x in pos:
            y = mul(x, a)
            c.path(list(shrink(pos[x], pos[y])), color="series1", width=0.8, arrow="->")
            z = mul(x, b)
            if pos[x] < pos[z]:
                c.path(list(shrink(pos[x], pos[z])), color="series2", width=0.8, dash="dashed")
        for x, p in pos.items():
            c.point(p, r=1.8)
            r = math.hypot(*p)
            if r > 1:
                q = (p[0] * (r + 0.36) / r, p[1] * (r + 0.36) / r)
            elif x == e:
                q = (p[0], p[1] - 0.62)                # inside the inner triangle, clear of its edges
            else:
                t = math.atan2(p[1], p[0]) + (1.31 if x == a else -1.31)     # below, between spoke and edge
                q = (p[0] + 0.33 * math.cos(t), p[1] + 0.33 * math.sin(t))
            c.label(q, name(x), pos="center", size="footnotesize")
        c.caption = cap
