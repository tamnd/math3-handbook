"""A15, Chapter 5, fig:fusn-focal. The focal subgroup of P = D_4 in five groups, computed from the products x^{-1}y of fused elements."""

from mhb.figlib import FULL, figure, tint


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def closure(gens):
    one = tuple(range(len(gens[0])))
    seen, todo = {one}, [one]
    while todo:
        g = todo.pop()
        for h in gens:
            k = mul(g, h)
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return seen


def cyc(n, *cycles):
    p = list(range(n))
    for c in cycles:
        for a, b in zip(c, c[1:] + c[:1]):
            p[a - 1] = b - 1
    return tuple(p)


def mat(rows):
    """The permutation of the vectors 1..7, read as (first, second, third coordinate) in binary."""
    out = []
    for v in range(1, 8):
        x = [v >> 2 & 1, v >> 1 & 1, v & 1]
        w = [sum(a * b for a, b in zip(r, x)) % 2 for r in rows]
        out.append(4 * w[0] + 2 * w[1] + w[2] - 1)
    return tuple(out)


X, Y = mat([(1, 1, 0), (0, 1, 0), (0, 0, 1)]), mat([(1, 0, 0), (0, 1, 1), (0, 0, 1)])
R4, S4 = cyc(4, [1, 2, 3, 4]), cyc(4, [1, 3])
R5, S5 = cyc(5, [1, 2, 3, 4]), cyc(5, [1, 3])
R6, S6 = cyc(6, [1, 2, 3, 4], [5, 6]), cyc(6, [1, 3], [5, 6])
GROUPS = [("D_4", 8, R4, S4, []), ("S_4", 24, R4, S4, [cyc(4, [1, 2])]), ("S_5", 120, R5, S5, [cyc(5, [1, 5])]),
          (r"\mathrm{GL}_3(2)", 168, mul(X, Y), X, [mat([(0, 1, 0), (1, 0, 0), (0, 0, 1)]), mat([(1, 0, 0), (0, 0, 1), (0, 1, 0)])]),
          ("A_6", 360, R6, S6, [cyc(6, [1, 2, 3]), cyc(6, [2, 3, 4]), cyc(6, [3, 4, 5]), cyc(6, [4, 5, 6])])]
NAMES = {(0, 0): "1", (1, 0): "r", (2, 0): "r^2", (3, 0): "r^3", (0, 1): "s", (1, 1): "rs", (2, 1): "r^2s", (3, 1): "r^3s"}


def elements(r, s):
    out, u = {}, tuple(range(len(r)))
    for i in range(4):
        out[(i, 0)], out[(i, 1)] = u, mul(u, s)
        u = mul(r, u)
    assert len(set(out.values())) == 8 and mul(s, mul(r, s)) == inv(r)
    return out


def focal(r, s, gens, order):
    group = closure([r, s] + gens)
    assert len(group) == order
    el = elements(r, s)
    P = set(el.values())
    quot = {mul(inv(x), y) for x in P for y in {mul(g, mul(x, inv(g))) for g in group} & P}
    foc = closure(sorted(quot))
    assert foc <= P
    return {k for k in el if el[k] in foc}


ALT = ("Five panels for the groups D4, S4, S5, GL3(2) and A6. Each panel shows the eight elements of D4 as circles, 1, r, r squared, r cubed in the left "
       "column and s, rs, r squared s, r cubed s in the right column. Filled circles form the focal subgroup: 1 and r squared for D4; 1, r squared, rs and r cubed s for S4 and "
       "S5; all eight elements for GL3(2) and A6. Below the panels stand the orders 2, 4, 4, 8, 8.")


@figure("a15-fusn-focal", size=(FULL, 2.4), panels=5, cols=5, alt=ALT)
def focal_figure(*cs):
    for c, (name, order, r, s, gens), n in zip(cs, GROUPS, (2, 4, 4, 8, 8)):
        foc = focal(r, s, gens, order)
        assert len(foc) == n
        assert n != 4 or foc == {(0, 0), (2, 0), (1, 1), (3, 1)}
        for (i, j), label in NAMES.items():
            x, y = 0.95 * j, -0.85 * i
            c.circle((x, y), 0.26, fill=tint("accent", 0.25) if (i, j) in foc else "white", color="ink", width=0.7)
            c.label((x + (0.26 if j else -0.26), y), label, pos="right" if j else "left", size="small", gap=1.5)
        c.label((0.475, 0.75), name, pos="center")
        c.label((0.475, -3.3), str(n), pos="center", color="accent")
        c.view(-0.75, 1.95, -3.6, 1.05)
