"""D14, Chapter 12, fig:inap-walk. A walk that stays in S on the graph G_3, and the chance to stay for t steps."""

import numpy as np

from mhb.figlib import FULL, figure, tint

N, D = 3, 8
V = [(x, y) for x in range(N) for y in range(N)]
A = np.zeros((9, 9))
for i, (x, y) in enumerate(V):
    for s in (2 * y, 2 * y + 1, -2 * y, -2 * y - 1):
        A[i, V.index(((x + s) % N, y))] += 1
    for s in (2 * x, 2 * x + 1, -2 * x, -2 * x - 1):
        A[i, V.index((x, (y + s) % N))] += 1
assert np.allclose(A, A.T) and np.allclose(A.sum(1), D)
SMALL = [v for v in V if v[0] and v[1]]
INDEX = [V.index(v) for v in SMALL]
LAM = sorted(abs(np.linalg.eigvalsh(A)))[-2]
assert np.isclose(LAM, 4.606, atol=1e-3)
MU = len(SMALL) / len(V)
B = A[np.ix_(INDEX, INDEX)]
STAY = [np.linalg.matrix_power(B, t).sum() / (9 * D**t) for t in range(4)]
BOUND = [MU * (MU + LAM / D * (1 - MU))**t for t in range(4)]
FREE = [MU**(t + 1) for t in range(4)]
assert np.allclose(STAY, [4 / 9, 20 / 72, 102 / 576, 524 / 4608])
assert np.isclose(BOUND[3], 0.1984, atol=1e-4) and np.isclose(FREE[3], 0.0390, atol=1e-4)
WALK = [(1, 1), (2, 1), (2, 2), (1, 2)]
for p, q in zip(WALK, WALK[1:]):
    assert A[V.index(p), V.index(q)] > 0 and p in SMALL and q in SMALL

ALT = ("Left: nine points in a square with the coordinates x and y from 0 to 2. Grey lines join points of the same "
       "row or column. The four points with x and y equal to 1 or 2 lie in a shaded square with the letter S. Three "
       "heavy arrows go round in it, from (1, 1) to (2, 1), (2, 2) and (1, 2). Right: a diagram with the number t of "
       "steps from 0 to 3. Three falling lines start at the same point at 0.44. The upper line, the bound, ends at "
       "0.20, the middle one, the walk, at 0.11, and the lower one, independent vertices, at 0.04.")

S = 1.25            # distance of the points on the left
X0, TX, TY = 5.6, 1.75, 7.0


@figure("d14-inap-walk", size=(FULL, 2.2), alt=ALT)
def walk(c):
    c.region([(0.62 * S, 0.62 * S), (2.38 * S, 0.62 * S), (2.38 * S, 2.38 * S), (0.62 * S, 2.38 * S)], k=0.85)
    for k in range(N):
        c.segment((0, k * S), (2 * S, k * S), color="muted", width=0.6)
        c.segment((k * S, 0), (k * S, 2 * S), color="muted", width=0.6)
        for flip in (False, True):
            pts = [(2 * S * s / 24, k * S - 0.32 * 4 * s / 24 * (1 - s / 24)) for s in range(25)]
            c.path([(q, p) for p, q in pts] if flip else pts, color="muted", width=0.6)
        c.label((k * S, -0.3), str(k) if k < 2 else "x = 2", pos="below", size="footnotesize")
        c.label((-0.3, k * S), str(k) if k < 2 else "y = 2", pos="left", size="footnotesize")
    for p, q in zip(WALK, WALK[1:]):
        a, b = np.array(p) * S, np.array(q) * S
        c.arrow(tuple(a), tuple(b - (b - a) / S * 0.1), color="accent", width=1.8)
    for v in V:
        c.point((v[0] * S, v[1] * S), r=2.4)
    c.label((2.38 * S, 2.38 * S), "S", pos="right", size="small", color="accent")
    c.segment((X0, 0), (X0 + 3.2 * TX, 0), width=0.6)
    c.segment((X0, 0), (X0, 0.47 * TY), width=0.6)
    for t in range(4):
        c.tick((X0 + t * TX, 0), (0, 1))
        c.label((X0 + t * TX, 0), str(t) if t < 3 else "t = 3", pos="below", size="footnotesize", gap=3)
    for y in (0.1, 0.2, 0.3, 0.4):
        c.tick((X0, y * TY), (1, 0))
        c.label((X0, y * TY), f"{y:.1f}", pos="left", size="footnotesize", gap=3)
    for row, color, dash, words in ((BOUND, "muted", "dashed", r"\text{bound}"), (STAY, "accent", "solid", r"\text{walk}"),
                                    (FREE, "ink", "solid", r"\text{independent}")):
        pts = [(X0 + t * TX, TY * p) for t, p in enumerate(row)]
        c.path(pts, color=color, width=1.2, dash=dash)
        for p in pts:
            c.point(p, color=color, r=1.9)
        c.label(pts[-1], words, pos="right", size="footnotesize", color="ink" if color == "muted" else color, gap=5)
