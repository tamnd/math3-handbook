"""D15, Chapter 5, fig:rwg-network. The network of ex:rwg-network: voltages and currents.

The program solves the harmonic equations at the vertices 1, 2 and 3 with fractions, with the voltage 8 at the vertex
0 and 0 at the vertex 4, and checks the voltages 8, 5, 4, 3, 0, the currents 3, 4, 1, 2, 1, 4, 3 on the edges 01, 02,
12, 13, 23, 24, 34, Kirchhoff's law at 1, 2 and 3, and the total current 7.
"""

from fractions import Fraction

from mhb.figlib import figure, style

EDGES = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4)]


def voltages():
    """Gauss-Seidel would only approach the answer; here the 3 x 3 system is solved exactly."""
    adj = {v: [] for v in range(5)}
    for a, b in EDGES:
        adj[a].append(b)
        adj[b].append(a)
    fixed = {0: Fraction(8), 4: Fraction(0)}
    free = [1, 2, 3]
    m = len(free)
    A = [[Fraction(0)] * (m + 1) for _ in range(m)]
    for i, v in enumerate(free):
        A[i][i] = Fraction(len(adj[v]))
        for w in adj[v]:
            if w in fixed:
                A[i][m] += fixed[w]
            else:
                A[i][free.index(w)] -= 1
    for c in range(m):
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(m):
            if r != c:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    v = dict(fixed)
    for i, x in enumerate(free):
        v[x] = A[i][m]
    return [v[i] for i in range(5)]


V = voltages()
assert V == [8, 5, 4, 3, 0]
I = [V[a] - V[b] for a, b in EDGES]
assert I == [3, 4, 1, 2, 1, 4, 3]
for x in (1, 2, 3):
    assert sum(V[a] - V[b] for a, b in EDGES if a == x) == sum(V[a] - V[b] for a, b in EDGES if b == x)
assert I[0] + I[1] == 7 and I[5] + I[6] == 7

ALT = ("A network of five vertices and seven edges. The vertex 0 is at the left, 1 and 2 are above and below to its "
       "right, 3 is at the upper right and 4 at the right. The edges are 01, 02, 12, 13, 23, 24 and 34. The voltages, "
       "in color, are 8 at 0, 5 at 1, 4 at 2, 3 at 3 and 0 at 4. An arrow on each edge points from the higher voltage "
       "to the lower one and carries the current: 3 on 01, 4 on 02, 1 on 12, 2 on 13, 1 on 23, 4 on 24 and 3 on 34. "
       "A wire below the network joins 0 and 4 through a battery marked 8 V.")

POS = [(0.0, 0.0), (1.3, 0.8), (1.3, -0.8), (2.6, 0.8), (3.9, 0.0)]
NAME_POS = ["left", "above", "below left", "above", "right"]
VOLT_POS = ["above", "above left", "below", "above right", "above"]
CUR_POS = ["above left", "below left", "left", "above", "right", "below right", "above right"]
BAT_Y = -1.45


@figure("d15-rwg-network", size=(0.75 * 5.3, 2.3), aspect="equal", alt=ALT)
def draw(c):
    for (a, b), i, lp in zip(EDGES, I, CUR_POS):
        p, q = POS[a], POS[b]
        if V[a] < V[b]:
            p, q = q, p
        c.segment(p, q, width=style.VECTOR)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = (q[0] - p[0]) * 0.12, (q[1] - p[1]) * 0.12
        c.arrow((mx - dx, my - dy), (mx + dx, my + dy), width=style.CURVE)
        c.label((mx, my), str(i), pos=lp, color="series1", size="footnotesize", gap=4.0)
    for v in range(5):
        c.point(POS[v], r=2.4)
        c.label(POS[v], str(v), pos=NAME_POS[v], size="footnotesize", gap=4.5)
        c.label(POS[v], str(V[v]), pos=VOLT_POS[v], color="series2", size="footnotesize", gap=6.0)
    mid = POS[4][0] / 2
    c.path([POS[0], (0.0, BAT_Y), (mid - 0.06, BAT_Y)], width=style.VECTOR)
    c.path([POS[4], (POS[4][0], BAT_Y), (mid + 0.06, BAT_Y)], width=style.VECTOR)
    c.segment((mid - 0.06, BAT_Y - 0.22), (mid - 0.06, BAT_Y + 0.22), width=style.CURVE)
    c.segment((mid + 0.06, BAT_Y - 0.11), (mid + 0.06, BAT_Y + 0.11), width=2.4)
    c.text((mid, BAT_Y - 0.22), "8 V", pos="below", size="footnotesize")
