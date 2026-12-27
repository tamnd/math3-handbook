"""A15, Chapter 5, fig:fusn-opening. The classes of the elements of D_4 in five groups that have it as a Sylow 2-subgroup.

The program lists each group as permutations and computes the classes. GL_3(2) acts on the seven nonzero vectors."""

from mhb.figlib import FULL, figure, tint

COLORS = {1: "white", 2: tint("series1", 0.7), 3: tint("series2", 0.6), 4: tint("series3", 0.65), 5: tint("series4", 0.65)}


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


def classes(r, s, gens, order):
    """The number of the fused class for each element r^i s^j of P."""
    group = closure([r, s] + gens)
    assert len(group) == order
    el, num, n = elements(r, s), {}, 0
    for key in [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1), (2, 1), (3, 1)]:
        if key in num:
            continue
        n += 1
        orbit = {mul(g, mul(el[key], inv(g))) for g in group}
        for k in el:
            if el[k] in orbit:
                num[k] = n
    return num


ALT = ("Five panels for the groups D4, S4, S5, GL3(2) and A6. Each panel shows the eight elements of D4 as circles in two columns, 1, r, r squared, "
       "r cubed on the left and s, rs, r squared s, r cubed s on the right, with a number for the class. In all panels 1 has the number 1, and r and r cubed have the "
       "number 2. For D4 the numbers of r squared, s, rs, r squared s, r cubed s are 3, 4, 5, 4, 5. For S4 and S5 they are 3, 4, 3, 4, 3. For GL3(2) and A6 all five are 3.")


@figure("a15-fusn-opening", size=(FULL, 2.2), panels=5, cols=5, alt=ALT)
def opening(*cs):
    want = [[3, 4, 5, 4, 5], [3, 4, 3, 4, 3], [3, 4, 3, 4, 3], [3] * 5, [3] * 5]
    for c, (name, order, r, s, gens), w in zip(cs, GROUPS, want):
        num = classes(r, s, gens, order)
        assert [num[k] for k in ((2, 0), (0, 1), (1, 1), (2, 1), (3, 1))] == w and num[(1, 0)] == num[(3, 0)] == 2
        for (i, j), n in num.items():
            x, y = 0.95 * j, -0.85 * i
            c.circle((x, y), 0.3, fill=COLORS[n], color="ink", width=0.7)
            c.label((x, y), str(n), pos="center", size="small")
            c.label((x + (0.3 if j else -0.3), y), NAMES[(i, j)], pos="right" if j else "left", size="small", gap=1.5)
        c.label((0.475, 0.75), name, pos="center")
        c.view(-0.75, 1.95, -2.95, 1.05)
