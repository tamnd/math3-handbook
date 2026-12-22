"""A9, Chapter 2, fig:sltw-tensor-grid. The weights of V(3) tensor V(2) on a grid."""

from mhb.figlib import FULL, figure

M, N = 3, 2
W = [[(M - 2 * i) + (N - 2 * j) for j in range(N + 1)] for i in range(M + 1)]
flat = [w for r in W for w in r]
assert [flat.count(w) for w in (5, 3, 1, -1, -3, -5)] == [1, 2, 3, 3, 2, 1]
assert all(W[i][j] == 5 - 2 * (i + j) for i in range(M + 1) for j in range(N + 1))

S = 0.62
X0, DX, DY = 3.0, 0.52, 0.42      # the diagram of the weights on the right
ALT = ("A grid with four rows v_0 to v_3 and three columns w_0 to w_2. The rows of weights are 5, 3, 1; then 3, 1, -1; "
       "then 1, -1, -3; then -1, -3, -5. Slanted lines join equal weights. "
       "On the right, dots over -5, -3, -1, 1, 3, 5 are stacked to the heights 1, 2, 3, 3, 2, 1.")


@figure("a9-sltw-tensor-grid", size=(FULL, 2.2), alt=ALT)
def grid(c):
    for i in range(M + 1):
        c.label((-0.75 * S, -i * S), f"v_{i}", pos="center", size="footnotesize")
        for j in range(N + 1):
            x, y = j * S, -i * S
            c.polygon([(x - S / 2, y - S / 2), (x + S / 2, y - S / 2), (x + S / 2, y + S / 2), (x - S / 2, y + S / 2)],
                      color="muted", width=0.5)
            c.label((x, y), str(W[i][j]), pos="center", size="footnotesize", halo=True)
    for j in range(N + 1):
        c.label((j * S, 0.75 * S), f"w_{j}", pos="center", size="footnotesize")
    for s in range(1, M + N):
        cells = [(i, s - i) for i in range(M + 1) if 0 <= s - i <= N]
        (i0, j0), (i1, j1) = cells[0], cells[-1]
        c.segment((j0 * S, -i0 * S), (j1 * S, -i1 * S), color="accent", width=0.8)
    base = -3 * S
    c.segment((X0 - 0.35, base), (X0 + 5 * DX + 0.35, base), color="muted", width=0.5)
    for k, w in enumerate(range(-5, 6, 2)):
        c.label((X0 + k * DX, base - 0.24), str(w), pos="center", size="footnotesize")
        for t in range(flat.count(w)):
            c.point((X0 + k * DX, base + (t + 0.7) * DY), color="accent", r=2.6)
