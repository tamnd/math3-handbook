"""N13, Chapter 12, fig:hkk-step. One step of the tree of Perron, and the tree for k = 3 with the reflections at the vertices.

Left: ratio 3/4. The program checks that the heart is in the union and that the ears have the area 2 (1/4)^2 |T|. Right: k = 3 with
the ratio 3/4 in each step. The program checks that the reflections are disjoint.
"""

from mhb.figlib import FULL, figure

AL, H, A = 0.75, 1.5, 1.15          # the ratio, the height and the abscissa of the vertex; the base is [0, 2]
S = 2 * (1 - AL)
LEFT = [(0, 0), (1, 0), (A, H)]
RIGHT = [(1 - S, 0), (2 - S, 0), (A - S, H)]
HEART = [(0, 0), (2 * AL, 0), (AL * A, AL * H)]


def line(tri, y):                   # the interval of the triangle at the height y
    t = y / H
    return (1 - t) * tri[0][0] + t * tri[2][0], (1 - t) * tri[1][0] + t * tri[2][0]


N, ears = 4000, 0.0
for q in range(N):
    y = (q + 0.5) * H / N
    (a, b), (c, d) = line(LEFT, y), line(RIGHT, y)
    both = max(b, d) - min(a, c) if max(a, c) <= min(b, d) else b - a + d - c
    t = y / (AL * H)
    if t < 1:
        lo, hi = t * HEART[2][0], (1 - t) * HEART[1][0] + t * HEART[2][0]
        assert min(a, c) - 1e-9 <= lo and hi <= max(b, d) + 1e-9
        both -= hi - lo
    ears += both * H / N
assert abs(ears / H - 2 * (1 - AL) ** 2) < 1e-4      # |T| = H


def tree(k, ratio):
    n = 2 ** k
    move, base, size = [0.0] * n, 1 / n, 1
    while size < n:
        for left in range(0, n, 2 * size):
            s = left / n + base - 2 * (1 - ratio) * base - (left + size) / n
            for j in range(left + size, left + 2 * size):
                move[j] += s
        base, size = 2 * ratio * base, 2 * size
    return move


K, TOP, HIGH = 8, 0.5, 0.95
MOVE = tree(3, AL)
assert abs(MOVE[-1] + 37 / 64) < 1e-12
TREE = [[(j / K + m, 0), ((j + 1) / K + m, 0), (TOP + m, HIGH)] for j, m in enumerate(MOVE)]
REFL = [[(2 * t[2][0] - p[0], 2 * t[2][1] - p[1]) for p in t] for t in TREE]
for i in range(K - 1):              # R_{i+1} is to the left of R_i at both ends, so everywhere between
    assert REFL[i + 1][2][0] < REFL[i][2][0] and REFL[i + 1][0][0] < REFL[i][1][0]

ALT = ("Left: two slanted triangles with a common part of their bases. A dark triangle at the bottom fills most of their union, and "
       "two light tips stand out at the top. A dashed outline shows the first triangle. Right: eight thin triangles that overlap "
       "below and have eight different vertices on one line. Above the line their reflections form a fan without overlaps.")


@figure("n13-hkk-step", size=(FULL * 0.95, 2.5), panels=2, share=False, alt=ALT)
def step(left, right):
    left.path([(0, 0), (2, 0), (A, H)], color="muted", width=0.6, dash="dashed", closed=True)
    left.region(LEFT, color="accent", k=0.8)
    left.region(RIGHT, color="accent", k=0.8)
    left.region(HEART, color="accent", k=0.45)
    for t in (LEFT, RIGHT):
        left.path(t, color="accent", width=0.9, closed=True)
    left.label((0.72, 0.4), r"\text{heart}", pos="center", size="small")
    left.caption = r"one step with $\alpha = \frac34$"
    for t in REFL:
        right.region(t, color="muted", k=0.75)
        right.path(t, color="muted", width=0.5, closed=True)
    for t in TREE:
        right.region(t, color="accent", k=0.7)
    for t in TREE:
        right.path(t, color="accent", width=0.6, closed=True)
    right.label((0.95, HIGH * 0.45), "T_j", pos="center", size="small")
    right.label((0.95, HIGH * 1.4), "R_j", pos="center", size="small")
    right.caption = r"$k = 3$ with the reflections"
