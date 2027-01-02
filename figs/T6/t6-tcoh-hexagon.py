"""T6, Chapter 1, fig:tcoh-hexagon. The exact hexagon of a cyclic group, with the orders for 0 -> Z -> Z[C_2] -> Z_- -> 0.

The program computes the orders of the Tate groups of the three modules over C_2 from the formulas
H^0 = M^G/N M and H^1 = ker N/(s - 1)M, and checks that the alternating product of the six orders is 1.
"""

from math import cos, gcd, radians, sin

from mhb.figlib import FULL, figure

MODULES = {"A": [[1]], "B": [[0, 1], [1, 0]], "C": [[-1]]}   # the matrix of the generator s of C_2


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a))] for i in range(len(a))]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a))] for i in range(len(a))]


def kernel(a):
    """A primitive vector that spans the kernel of a, or None if the kernel is 0. The rank of a is 1 or 2 here."""
    r = len(a)
    if r == 1:
        return [1] if a[0][0] == 0 else None
    row = next((x for x in a if any(x)), None)
    if row is None or a[0][0] * a[1][1] - a[0][1] * a[1][0] != 0:
        return None
    g = gcd(row[0], row[1])
    return [-row[1] // g, row[0] // g]


def index(a, b):
    """The index of the image of b in the kernel of a, where the image lies in the kernel and the kernel has rank <= 1."""
    v = kernel(a)
    if v is None:
        return 1
    k = 0
    for j in range(len(b)):
        col = [b[i][j] for i in range(len(b))]
        i = next(i for i in range(len(v)) if v[i])
        assert all(col[t] * v[i] == col[i] * v[t] for t in range(len(v)))
        k = gcd(k, col[i] // v[i])
    return abs(k)


ORDERS = {}
for name, s in MODULES.items():
    one = [[int(i == j) for j in range(len(s))] for i in range(len(s))]
    ORDERS[name] = (index(sub(s, one), add(s, one)), index(add(s, one), sub(s, one)))
assert ORDERS == {"A": (2, 1), "B": (1, 1), "C": (1, 2)}
SIX = [ORDERS["A"][0], ORDERS["B"][0], ORDERS["C"][0], ORDERS["A"][1], ORDERS["B"][1], ORDERS["C"][1]]
assert SIX[0] * SIX[2] * SIX[4] == SIX[1] * SIX[3] * SIX[5]

NAMES = [r"\widehat{H}^0(G, A)", r"\widehat{H}^0(G, B)", r"\widehat{H}^0(G, C)",
         r"\widehat{H}^1(G, A)", r"\widehat{H}^1(G, B)", r"\widehat{H}^1(G, C)"]
ANGLES = [150, 90, 30, -30, -90, -150]
RX, RY = 3.6, 2.4
PTS = [(RX * cos(radians(a)), RY * sin(radians(a))) for a in ANGLES]

ALT = ("Six groups on a hexagon, joined by arrows in the clockwise order: H hat 0 of A, of B, of C, then H hat 1 of A, of "
       "B, of C, and back to H hat 0 of A. The two arrows from C to A are the connecting maps delta. Under each group "
       "is its order for A = Z, B = Z[C_2], C = Z_-: the orders 2, 1, 1, 1, 1, 2.")


@figure("t6-tcoh-hexagon", size=(FULL * 0.75, 2.3), alt=ALT)
def plot(c):
    c.view(-5.3, 5.3, -3.25, 3.0)
    for (x, y), name, k in zip(PTS, NAMES, SIX):
        c.label((x, y), name, pos="center", size="small", gap=0)
        c.label((x, y - 0.5), rf"\text{{order }} {k}", pos="center", size="scriptsize", color="muted", gap=0)
    for i in range(6):
        (x0, y0), (x1, y1) = PTS[i], PTS[(i + 1) % 6]
        delta = i in (2, 5)
        if abs(x1 - x0) < 1e-9:  # a vertical arrow keeps clear of the order under the upper group
            up, down = (x0, max(y0, y1) - 0.86), (x0, min(y0, y1) + 0.53)
            p, q = (down, up) if y1 > y0 else (up, down)
        else:
            p, q = (x0 + 0.33 * (x1 - x0), y0 + 0.33 * (y1 - y0)), (x0 + 0.67 * (x1 - x0), y0 + 0.67 * (y1 - y0))
        c.arrow(p, q, color="accent" if delta else "ink", width=0.8)
        if delta:
            c.label((x0 - 0.35 if x0 > 0 else x0 + 0.35, 0), r"\delta", pos="center", size="footnotesize",
                    color="accent", gap=0)
