"""D13, Chapter 4, fig:dml-covers. Left: the condition on covers, x ^ y <. x gives y <. x v y. Right: the ladder of
the proof of prop:dml-weak-cover, with the chain y_0 <. y_1 <. y_2 <. y_3 and the elements x_i = x v y_i. Checked:
in the ladder, the order y_i <= y_j and x_i <= x_j for i <= j, y_i <= x_j for i <= j, is the product of a chain with
four elements and a chain with two, and each rung y_i x_i is a cover."""

from mhb.figlib import figure

K = 3
ELEMS = [("y", i) for i in range(K + 1)] + [("x", i) for i in range(K + 1)]


def le(u, v):
    (s, i), (t, j) = u, v
    return i <= j and not (s == "x" and t == "y")


# The map to the product of chains: y_i -> (i, 0), x_i -> (i, 1), an isomorphism of orders.
PROD = {u: (u[1], 0 if u[0] == "y" else 1) for u in ELEMS}
assert all(le(u, v) == (PROD[u][0] <= PROD[v][0] and PROD[u][1] <= PROD[v][1]) for u in ELEMS for v in ELEMS)


def covers(u, v):
    return u != v and le(u, v) and not any(le(u, w) and le(w, v) and w not in (u, v) for w in ELEMS)


assert all(covers(("y", i), ("x", i)) for i in range(K + 1))
EDGES = [(u, v) for u in ELEMS for v in ELEMS if covers(u, v)]
assert len(EDGES) == 3 * K + 1    # K steps on each rail and K + 1 rungs

LAD = {u: ((0.0 if u[0] == "y" else 1.1), u[1] * 0.8 + (0.8 if u[0] == "x" else 0.0)) for u in ELEMS}
LAD_LAB = {("y", 0): r"y_0 = x \wedge y", ("y", K): f"y_{K} = y", ("x", 0): "x_0 = x", ("x", K): rf"x_{K} = x \vee y"}

ALT = ("Two diagrams. Left: four dots, x meet y at the bottom, x on the left, y on the right and x join y at the top. "
       "A double line joins x meet y to x, and a double line joins y to x join y. The other two sides are dashed. "
       "Right: a ladder with two rails. The left rail goes up from y_0, equal to x meet y, to y_3, equal to y. The "
       "right rail goes up from x_0, equal to x, to x_3, equal to x join y, one step higher. Each rung from y_i up to "
       "x_i is a double line.")


def double(c, p, q, color="accent"):
    d = (q[0] - p[0], q[1] - p[1])
    n = (d[0] ** 2 + d[1] ** 2) ** 0.5
    o = (-d[1] / n * 0.045, d[0] / n * 0.045)
    for s in (1, -1):
        c.segment((p[0] + s * o[0], p[1] + s * o[1]), (q[0] + s * o[0], q[1] + s * o[1]), color=color, width=0.6)


@figure("d13-dml-covers", size=(4.2, 2.6), aspect="equal", alt=ALT)
def draw(c):
    m, x, y, j = (0, 0), (-0.8, 0.8), (0.8, 1.4), (0, 2.2)
    double(c, m, x)
    double(c, y, j)
    c.segment(m, y, dash="dashed", width=0.6)
    c.segment(x, j, dash="dashed", width=0.6)
    for p, t, pos in ((m, r"x \wedge y", "below"), (x, "x", "left"), (y, "y", "right"), (j, r"x \vee y", "above")):
        c.point(p, label=t, pos=pos, r=2.2, size="footnotesize")
    ox = 2.6
    for u, v in EDGES:
        p, q = (LAD[u][0] + ox, LAD[u][1]), (LAD[v][0] + ox, LAD[v][1])
        if u[0] == "y" and v[0] == "x":
            double(c, p, q)
        else:
            c.segment(p, q, width=0.6)
    for u, (px, py) in LAD.items():
        lab = LAD_LAB.get(u, f"{u[0]}_{u[1]}")
        c.point((px + ox, py), label=lab, pos="left" if u[0] == "y" else "right", r=2.0, size="footnotesize")
