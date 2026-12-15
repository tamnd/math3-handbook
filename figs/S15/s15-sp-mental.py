"""S15, Chapter 4, fig:sp-mental.

(a) A square 8 by 8 of unit squares; its top row of 8 is shaded. (b) 7 of the shaded squares stand as a new column
on the right of the 8 by 7 part: a rectangle 9 by 7. The eighth square is left over, drawn apart with a dashed
edge. So 9 * 7 = 8^2 - 1.
"""
from mhb.figlib import WIDE, figure, style

N = 8
assert (N + 1) * (N - 1) == N * N - 1 == 63
U = 0.28


def cell(c, i, j, k, dash="solid"):
    x0, y0 = i * U, j * U
    c.region([(x0, y0), (x0 + U, y0), (x0 + U, y0 + U), (x0, y0 + U)], color="accent", k=k, edge="ink",
             width=style.CONSTR)
    if dash != "solid":
        c.path([(x0, y0), (x0 + U, y0), (x0 + U, y0 + U), (x0, y0 + U)], closed=True, color="ink", dash=dash,
               width=style.VECTOR)


@figure("s15-sp-mental", size=(WIDE, 1.6), panels=2, alt="Left: a square of 8 by 8 small squares; the top row is shaded. Right: 7 shaded squares stand as a column on the right of an 8 by 7 rectangle, which makes a rectangle 9 by 7; one shaded square is left over at the top right, apart from the rectangle.")
def mental(a, b):
    for i in range(N):
        for j in range(N):
            cell(a, i, j, 0.75 if j == N - 1 else 0.96)
    a.label((N * U / 2, 0), "8", pos="below", size="footnotesize")
    a.label((0, N * U / 2), "8", pos="left", size="footnotesize")
    a.caption = r"$8^2 = 64$"
    for i in range(N):
        for j in range(N - 1):
            cell(b, i, j, 0.96)
    for j in range(N - 1):
        cell(b, N, j, 0.75)
    cell(b, N + 0.5, N - 1 + 0.5, 0.75, dash="dashed")
    b.label(((N + 1) * U / 2, 0), "9", pos="below", size="footnotesize")
    b.label((0, (N - 1) * U / 2), "7", pos="left", size="footnotesize")
    b.caption = r"$9 \cdot 7 = 64 - 1$"
