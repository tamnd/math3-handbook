"""A15, Chapter 2, fig:pgrp-class. The lower central series of three groups of order 32.

The program finds the series of D_16, D_8 x Z/2 and M_32 from the products of their elements."""

from mhb.figlib import FULL, figure


def split(m, u):     # Z/m with s r s^-1 = r^u and s^2 = 1, elements (i, j) for r^i s^j
    return lambda a, b: ((a[0] + (u * b[0] if a[1] else b[0])) % m, (a[1] + b[1]) % 2)


def times2(mul):
    return lambda a, b: (*mul(a[:2], b[:2]), (a[2] + b[2]) % 2)


GROUPS = {
    "D_{16}": (split(16, -1), [(i, j) for i in range(16) for j in range(2)]),
    r"D_8 \times \mathbb{Z}/2": (times2(split(8, -1)), [(i, j, k) for i in range(8) for j in range(2) for k in range(2)]),
    "M_{32}": (split(16, 9), [(i, j) for i in range(16) for j in range(2)]),
}


def lower(mul, elems):
    one = tuple(0 for _ in elems[0])
    inv = {a: b for a in elems for b in elems if mul(a, b) == one}

    def close(gens):
        out, todo = {one}, [one]
        while todo:
            x = todo.pop()
            for h in gens:
                y = mul(x, h)
                if y not in out:
                    out.add(y)
                    todo.append(y)
        return out

    orders, term = [len(elems)], set(elems)
    while len(term) > 1:
        term = close({mul(mul(a, b), mul(inv[a], inv[b])) for a in elems for b in term})
        orders.append(len(term))
    return orders


SERIES = {g: lower(*v) for g, v in GROUPS.items()}
assert list(SERIES.values()) == [[32, 8, 4, 2, 1], [32, 4, 2, 1], [32, 2, 1]]
LEVEL = {2**k: k for k in range(6)}
ALT = ("Three vertical lines with the levels 32, 16, 8, 4, 2 and 1. For D16 there are points at 32, 8, 4, 2 and 1, named gamma 1 to gamma 5. For "
       "D8 times Z/2 there are points at 32, 4, 2 and 1, named gamma 1 to gamma 4. For M32 there are points at 32, 2 and 1, "
       "named gamma 1 to gamma 3.")


@figure("a15-pgrp-class", size=(FULL, 2.7), alt=ALT)
def classes(c):
    h, xs = 0.62, [1.2, 4.2, 7.2]
    for n, k in LEVEL.items():
        c.segment((0, h * k), (8.6, h * k), color="light", width=0.5)
        c.label((0, h * k), str(n), pos="left", size="footnotesize", color="muted")
    for x, (g, orders) in zip(xs, SERIES.items()):
        for a, b in zip(orders, orders[1:]):
            c.segment((x, h * LEVEL[a]), (x, h * LEVEL[b]), color="accent", width=1.6)
        for i, n in enumerate(orders):
            c.point((x, h * LEVEL[n]), rf"\gamma_{i + 1}", pos="right", r=2.8, size="footnotesize", gap=5, halo=True)
        c.label((x, h * 5.75), g, pos="center")
