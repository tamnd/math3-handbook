"""A3, Chapter 7, fig:sdp-torus-grid. The group Z/3 x Z/4 as a grid on a torus, and its isomorphism with Z/12.

Left: the twelve pairs (a, b), with a in Z/3 across and b in Z/4 up. A solid arrow adds (1, 0) and a dashed arrow adds
(0, 1). The arrows that leave the grid on the right come back on the left, and those that leave at the top come back at
the bottom, as on a torus; we draw them as short stubs. Right: the cell (a, b) holds the k with k(1, 1) = (a, b), that is,
k mod 3 = a and k mod 4 = b. The program checks that each k from 0 to 11 lands in its own cell, as the Chinese remainder
theorem says.
"""

from mhb.figlib import FULL, figure

M, N = 3, 4
CELL = {}
for k in range(M * N):
    CELL[(k % M, k % N)] = k
assert len(CELL) == M * N

ALT = ("Left: a grid of twelve dots labelled (a, b), three across and four up, with solid arrows to the right and dashed "
       "arrows upward, and stubs at the right and top edges where the arrows wrap around. Right: a three by four table "
       "whose cell (a, b) holds the number k from 0 to 11 with k mod 3 = a and k mod 4 = b; every number appears once.")


@figure("a3-sdp-torus-grid", size=(FULL, 2.6), panels=2, alt=ALT)
def torus(left, right):
    for a in range(M):
        for b in range(N):
            p = (1.4 * a, b)
            q = (1.4 * (a + 1), b)
            if a + 1 < M:
                left.path([(p[0] + 0.25, p[1]), (q[0] - 0.25, q[1])], color="series1", width=0.8, arrow="->")
            else:
                left.path([(p[0] + 0.25, p[1]), (p[0] + 0.7, p[1])], color="series1", width=0.8, arrow="->")
            if b + 1 < N:
                left.path([(p[0], p[1] + 0.2), (p[0], p[1] + 0.8)], color="series2", width=0.8, dash="dashed",
                          arrow="->")
            else:
                left.path([(p[0], p[1] + 0.2), (p[0], p[1] + 0.55)], color="series2", width=0.8, dash="dashed",
                          arrow="->")
            left.point(p, r=1.6)
            left.label((p[0] - 0.08, p[1] - 0.05), f"({a},{b})", pos="below left", size="scriptsize")
    left.caption = r"adding $(1,0)$ and $(0,1)$ in $\mathbb{Z}/3 \times \mathbb{Z}/4$"
    for a in range(M):
        for b in range(N):
            x, y = 0.8 * a, 0.8 * b
            right.polygon([(x, y), (x + 0.8, y), (x + 0.8, y + 0.8), (x, y + 0.8)], color="muted", width=0.5)
            right.label((x + 0.4, y + 0.4), str(CELL[(a, b)]), pos="center", size="footnotesize")
    for a in range(M):
        right.label((0.8 * a + 0.4, -0.25), str(a), pos="center", size="scriptsize", color="muted")
    for b in range(N):
        right.label((-0.25, 0.8 * b + 0.4), str(b), pos="center", size="scriptsize", color="muted")
    right.label((1.2, -0.6), "a", pos="center", size="footnotesize")
    right.label((-0.6, 1.6), "b", pos="center", size="footnotesize")
    right.caption = r"the cell $(k \bmod 3, k \bmod 4)$ holds $k$"
