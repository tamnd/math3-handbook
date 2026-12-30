"""D15, Chapter 5, fig:rwg-c4. The cycle C_4, without and with the chord 02, and the mean times to reach the vertex 2.

The program solves the first-step equations exactly with fractions and checks the values 4, 3, 0, 3 on C_4 and
5/2, 9/4, 0, 9/4 with the chord.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def hitting(n, edges, target):
    """Mean times to reach target, by Gauss-Jordan elimination on the first-step equations."""
    adj = {v: [] for v in range(n)}
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    rows = [v for v in range(n) if v != target]
    idx = {v: i for i, v in enumerate(rows)}
    m = len(rows)
    A = [[Fraction(0)] * (m + 1) for _ in range(m)]
    for v in rows:
        i = idx[v]
        A[i][i] += 1
        A[i][m] = Fraction(1)
        for w in adj[v]:
            if w != target:
                A[i][idx[w]] -= Fraction(1, len(adj[v]))
    for c in range(m):
        p = next(r for r in range(c, m) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(m):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    h = [Fraction(0)] * n
    for v in rows:
        h[v] = A[idx[v]][m]
    return h


C4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
H1 = hitting(4, C4, 2)
H2 = hitting(4, C4 + [(0, 2)], 2)
assert H1 == [4, 3, 0, 3]
assert H2 == [Fraction(5, 2), Fraction(9, 4), 0, Fraction(9, 4)]

ALT = ("Two squares standing on a corner, side by side. In each, the vertex 0 is at the left, 1 at the top, 2 at the "
       "right and 3 at the bottom. In the left square each vertex carries the mean time to reach 2: 4 at 0, 3 at 1, "
       "0 at 2 and 3 at 3. The right square has a colored chord from 0 to 2, and the values 5/2 at 0, 9/4 at 1, "
       "0 at 2 and 9/4 at 3.")

CHORD = "series1"
POS = [(0.0, 0.0), (0.8, 0.8), (1.6, 0.0), (0.8, -0.8)]
NAME_POS = ["left", "above", "right", "below"]
VAL_POS = ["below left", "above right", "below right", "below right"]


def fmt(x):
    return str(x.numerator) if x.denominator == 1 else r"\tfrac{%d}{%d}" % (x.numerator, x.denominator)


def panel(c, ox, h, chord):
    pts = [(x + ox, y) for x, y in POS]
    for a, b in C4:
        c.segment(pts[a], pts[b], width=style.VECTOR)
    if chord:
        c.segment(pts[0], pts[2], color=CHORD, width=style.CURVE)
    for v in range(4):
        c.point(pts[v], r=2.4)
        c.label(pts[v], str(v), pos=NAME_POS[v], size="footnotesize")
        c.label(pts[v], fmt(h[v]), pos=VAL_POS[v], color="series2", size="footnotesize", gap=6.0)


@figure("d15-rwg-c4", size=(0.8 * FULL, 1.9), aspect="equal", alt=ALT)
def draw(c):
    panel(c, 0.0, H1, False)
    panel(c, 2.6, H2, True)
