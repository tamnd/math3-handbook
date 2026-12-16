"""A4, Chapter 10, fig:canf-gl2-classes. The 12 similarity classes of 2 x 2 matrices over F_3.

Four rows, one for each type of prop:canf-classes-gl2: scalar, J_2(a), two eigenvalues, no eigenvalue. Each box is
one class, labelled with its invariant factors, and its width is the number of matrices in the class; the classes
of singular matrices are shaded. The method: the program lists the 81 matrices, splits them into orbits under
conjugation by the 48 invertible matrices, and checks the orbit sizes 1, 8, 12, 6 for the four types, the counts
3 + 3 + 3 + 3 = 12, and the 8 invertible classes of the sizes 1, 1, 8, 8, 12, 6, 6, 6.
"""

from itertools import product

from mhb.figlib import FULL, figure

Q = 3
MATS = [((a, b), (c, d)) for a, b, c, d in product(range(Q), repeat=4)]


def mul(m, n):
    return tuple(tuple(sum(m[i][k] * n[k][j] for k in range(2)) % Q for j in range(2)) for i in range(2))


def det(m):
    return (m[0][0] * m[1][1] - m[0][1] * m[1][0]) % Q


def inv(m):
    di = pow(det(m), -1, Q)
    return ((m[1][1] * di % Q, -m[0][1] * di % Q), (-m[1][0] * di % Q, m[0][0] * di % Q))


GL = [m for m in MATS if det(m)]
assert len(GL) == 48
ORBITS, SEEN = [], set()
for m in MATS:
    if m not in SEEN:
        orb = {mul(mul(s, m), inv(s)) for s in GL}
        SEEN |= orb
        ORBITS.append(orb)
assert len(ORBITS) == 12 and sum(len(o) for o in ORBITS) == 81


def lin(r):
    return "x" if r == 0 else f"x - {r}"


def kind(m):
    """The type of m and the label of its class: the invariant factors, with the trace and determinant of chi."""
    tr, dt = (m[0][0] + m[1][1]) % Q, det(m)
    roots = [r for r in range(Q) if (r * r - tr * r + dt) % Q == 0]
    if m[0][1] == m[1][0] == 0 and m[0][0] == m[1][1]:
        return 0, f"{lin(m[0][0])},\\ {lin(m[0][0])}"
    if len(roots) == 1:
        return 1, f"{lin(roots[0])}^2" if roots[0] == 0 else f"({lin(roots[0])})^2"
    if len(roots) == 2:
        return 2, (lin(0) if roots[0] == 0 else f"({lin(roots[0])})") + f"({lin(roots[1])})"
    b, c = (-tr) % Q, dt
    return 3, "x^2" + (f" + {b}x" if b == 2 else " + x" if b == 1 else "") + f" + {c}"


CLASSES = sorted(((kind(next(iter(o))), len(o), any(det(m) == 0 for m in o)) for o in ORBITS),
                 key=lambda t: (t[0][0], len(t[0][1]), t[0][1]))
for (t, _), size, _ in CLASSES:
    assert size == [1, 8, 12, 6][t]
assert [sum(1 for (t, _), _, _ in CLASSES if t == k) for k in range(4)] == [3, 3, 3, 3]
assert sorted(len(o) for o in ORBITS if all(det(m) for m in o)) == sorted([1, 1, 8, 8, 12, 6, 6, 6])
assert {lab for (t, lab), _, _ in CLASSES if t == 3} == {"x^2 + 1", "x^2 + x + 2", "x^2 + 2x + 2"}
assert [sum(1 for (t, _), _, sing in CLASSES if t == k and sing) for k in range(4)] == [1, 1, 2, 0]

NAMES = [r"\text{scalar}", r"J_2(a)", r"\text{two eigenvalues}", r"\text{no eigenvalue}"]

ALT = ("Four rows of boxes, one row for each type, with widths in proportion to the class sizes. Row scalar: three "
       "thin boxes of size 1, for x twice, x minus 1 twice and x minus 2 twice. Row J 2 of a: three boxes of size 8, "
       "for x squared, (x minus 1) squared and (x minus 2) squared. Row two eigenvalues: three boxes of size 12, for "
       "x(x minus 1), x(x minus 2) and (x minus 1)(x minus 2). Row no eigenvalue: three boxes of size 6, for x "
       "squared plus 1, x squared plus x plus 2 and x squared plus 2 x plus 2. The boxes with the root 0 are shaded: "
       "one in each of the first two rows and two in the third.")

U, H, GAP = 0.105, 0.42, 0.06


@figure("a4-canf-gl2-classes", size=(FULL, 2.5), alt=ALT)
def gl2_classes(c):
    for t in range(4):
        y = -(t + 1) * (H + 0.18)
        c.label((-0.12, y + H / 2), NAMES[t], pos="left", size="footnotesize")
        x = 0.0
        for (tt, lab), size, sing in CLASSES:
            if tt != t:
                continue
            w = size * U
            box = [(x, y), (x + w, y), (x + w, y + H), (x, y + H)]
            if sing:
                c.region(box, color="accent")
            c.path(box, closed=True, color="ink", width=0.5)
            if t == 0:
                c.label((x + w, y + H / 2), lab, pos="right", size="scriptsize", gap=3)
                x += w + 1.15
            else:
                c.label((x + w / 2, y + H / 2), lab, pos="center", size="scriptsize", gap=0)
                x += w + GAP
