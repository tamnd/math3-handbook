"""S20, Chapter 9, fig:sqc-gnomon-square (04-sqc-cubes.md).

A square of side T_4 = 10 cut into four L-shapes. With T_0 = 0, L-shape k holds the strip 0 <= x <= T_k,
T_{k-1} <= y <= T_k and the strip T_{k-1} <= x <= T_k, 0 <= y <= T_{k-1}. Its area is k^3. It is cut into squares of
side k from the outer ends of its two arms; for even k the two ends left over are halves of one square. The L-shapes alternate between two tints. Braces at the bottom show the side parts 1, 2, 3, 4.
"""
from mhb.figlib import FULL, figure

N = 4
T = [k * (k + 1) // 2 for k in range(N + 1)]


def pieces(k):
    """The squares (x0, y0, x1, y1, half) of L-shape k."""
    a, b = T[k - 1], T[k]
    out = []
    x = 0
    while x + k <= b:                        # the horizontal arm, from the left end
        out.append((x, a, x + k, b, False))
        x += k
    if x < b:
        out.append((x, a, b, b, True))
    y = 0
    while y + k <= a:                        # the vertical arm, from the bottom end
        out.append((a, y, b, y + k, False))
        y += k
    if y < a:
        out.append((a, y, b, a, True))
    return out


for k in range(1, N + 1):
    ps = pieces(k)
    area = sum((x1 - x0) * (y1 - y0) for x0, y0, x1, y1, _ in ps)
    assert area == k ** 3
    assert sum(1 for p in ps if not p[4]) + sum(1 for p in ps if p[4]) / 2 == k
assert sum(k ** 3 for k in range(1, N + 1)) == T[N] ** 2 == 100
SC = 0.25


@figure("s20-sqc-gnomon-square", size=(FULL * 0.45, 2.7), alt="A square of side 10 cut into four L-shapes of alternating shades. The L-shape number k is made of k squares of side k: one square of side 1 in the corner, then two squares of side 2, three of side 3 and four of side 4. For sides 2 and 4, one of the squares is cut in two halves that meet at the bend of the L.")
def gnomon_square(c):
    for k in range(1, N + 1):
        for x0, y0, x1, y1, half in pieces(k):
            pts = [(x0 * SC, y0 * SC), (x1 * SC, y0 * SC), (x1 * SC, y1 * SC), (x0 * SC, y1 * SC)]
            c.region(pts, color="accent", k=0.5 if k % 2 else 0.85, edge="ink", width=0.6)
            if not half:
                c.label(((x0 + x1) / 2 * SC, (y0 + y1) / 2 * SC), f"{k}^2", pos="center", size="footnotesize")
    for k in range(1, N + 1):
        c.brace((T[k] * SC, -0.05), (T[k - 1] * SC, -0.05), label=str(k), size="footnotesize")
