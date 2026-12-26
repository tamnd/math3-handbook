"""C9, Chapter 7, fig:eccp-isogeny-graph. The graph of supersingular curves over F_{179^2} with isogenies of degree 2.

The program starts at y^2 = x^3 - x, with j = 1728 = 117, and takes the three isogenies of degree 2 from each curve
by the formulas of Velu: for the kernel {O, (x0, 0)} it puts v = 3x0^2 + A, A' = A - 5v and B' = B - 7 x0 v. It
asserts that it finds 16 = [179/12] + 2 j-invariants, the number of supersingular j-invariants for p = 11 mod 12, so
the graph is connected. It draws each edge once and the loop at 1728, and it marks the walk of the hash of Charles,
Goren and Lauter on the bits 010010, with the order of the text, and asserts that 101101 visits the same vertices.
"""

from mhb.figlib import figure, style, tint

p = 179


def add(u, v):
    return ((u[0] + v[0]) % p, (u[1] + v[1]) % p)


def sub(u, v):
    return ((u[0] - v[0]) % p, (u[1] - v[1]) % p)


def mul(u, v):
    return ((u[0] * v[0] - u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)


def inv(u):
    n = pow((u[0] * u[0] + u[1] * u[1]) % p, -1, p)
    return (u[0] * n % p, -u[1] * n % p)


def c(n):
    return (n % p, 0)


SQRT = {}
for a in range(p):
    for b in range(p):
        SQRT.setdefault(mul((a, b), (a, b)), (a, b))


def jinv(E):
    A, B, _ = E
    a3 = mul(c(4), mul(A, mul(A, A)))
    return mul(mul(c(1728), a3), inv(add(a3, mul(c(27), mul(B, B)))))


def step(E, k):
    A, B, R = E
    x0, ri = R[k], R[(k + 1) % 3]
    v = add(mul(c(3), mul(x0, x0)), A)
    A2, B2 = sub(A, mul(c(5), v)), sub(B, mul(c(7), mul(x0, v)))
    X = add(ri, mul(v, inv(sub(ri, x0))))
    s = SQRT[sub(c(0), add(mul(c(3), mul(X, X)), mul(c(4), A2)))]
    h = inv(c(2))
    r1, r2 = sorted([mul(sub(s, X), h), mul(sub(c(0), add(s, X)), h)])
    for r in (X, r1, r2):
        assert add(mul(r, add(mul(r, r), A2)), B2) == (0, 0)
    return (A2, B2, (X, r1, r2))


E0 = (c(-1), c(0), (c(0), c(1), c(-1)))
order, curve, ends = [jinv(E0)], {jinv(E0): E0}, {}
for j in order:
    ends[j] = []
    for k in range(3):
        D = step(curve[j], k)
        ends[j].append(jinv(D))
        if jinv(D) not in curve:
            curve[jinv(D)] = D
            order.append(jinv(D))
assert len(order) == p // 12 + 2 == 16 and order[0] == (117, 0)
idx = {j: n for n, j in enumerate(order)}
EDGES = sorted({tuple(sorted((idx[j], idx[e]))) for j in order for e in ends[j]})


def walk(bits):
    E, out = E0, [0]
    for b in bits:
        E = step(E, 1 + b)
        out.append(idx[jinv(E)])
    return out


BITS = [0, 1, 0, 0, 1, 0]
WALK = walk(BITS)
assert WALK == [0, 1, 3, 6, 8, 11, 13] == walk([1 - b for b in BITS])
assert order[14] == (0, 0) and ends[(0, 0)] == [order[11]] * 3

POS = {0: (0, 0), 1: (1.3, 0), 2: (2.6, 0.95), 3: (2.6, -0.95), 4: (3.9, 1.65), 6: (3.9, 0.55), 5: (3.9, -0.55),
       7: (3.9, -1.65), 8: (5.2, 1.5), 9: (5.2, 0.4), 10: (5.2, -1.1), 11: (6.5, 1.25), 12: (6.5, -0.65),
       14: (7.8, 1.9), 13: (7.8, 0.6), 15: (7.8, -0.7)}


def name(j):
    a, b = j
    return str(a) if b == 0 else "%d+%di" % (a, b)


ALT = ("A graph with 16 dots, one for each supersingular j-invariant over the field with 179^2 elements, set in "
       "seven columns by their distance from j = 1728, which is 117. Each dot carries its j-invariant, such as 107+99i. "
       "Lines join two dots when an isogeny of degree 2 joins the curves; 117 has a loop. A walk of six steps in the "
       "accent colour goes from 117 through 22, 107+80i, 5+115i, 61, 121 to 112, with the bits 0, 1, 0, 0, 1, 0 "
       "written on its steps.")


@figure("c9-eccp-isogeny-graph", size=(5.2, 2.5), aspect="equal", alt=ALT)
def graph(cv):
    cv.view(-0.75, 8.6, -2.2, 2.45)
    on_walk = set(zip(WALK, WALK[1:])) | set(zip(WALK[1:], WALK))
    for a, b in EDGES:
        if a == b:
            cv.circle((POS[a][0] - 0.28, POS[a][1]), 0.28, color=tint("ink", 0.5), width=style.CONSTR)
        elif (a, b) not in on_walk:
            cv.segment(POS[a], POS[b], color=tint("ink", 0.45), width=style.CONSTR)
    for t, (a, b) in enumerate(zip(WALK, WALK[1:])):
        cv.arrow(POS[a], POS[b], color="accent")
        m = ((POS[a][0] + POS[b][0]) / 2, (POS[a][1] + POS[b][1]) / 2)
        cv.label(m, str(BITS[t]), pos="auto", color="accent", size="scriptsize", gap=2, halo=True)
    for n, j in enumerate(order):
        cv.point(POS[n], color="accent" if n in WALK else "ink", r=1.8)
        cv.label(POS[n], name(j), pos="auto", size="scriptsize", gap=3, halo=True)
