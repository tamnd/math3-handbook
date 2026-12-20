"""F5, Chapter 13, fig:mrdp-examples. The composites as the values of (x_1 + 2)(x_2 + 2), the equation Composites
of examples/F5/dioph.

Left: a 7 x 7 grid with the value (x_1 + 2)(x_2 + 2) at each point with x_1, x_2 <= 6. Right: the numbers 1 to 40
in four rows of ten, a cell filled when the number is a value at a point with x_1, x_2 <= 18. The program checks
that the filled cells are exactly the composites up to 40, and that each composite up to 40 has a factor pair with
both factors from 2 to 20.
"""
from mhb.figlib import FULL, figure, tint

G, TOP, H = 6, 40, 18
VALUES = {(x1 + 2) * (x2 + 2) for x1 in range(H + 1) for x2 in range(H + 1)}
COMPOSITES = {n for n in range(2, TOP + 1) if any(n % p == 0 for p in range(2, n))}
assert {v for v in VALUES if v <= TOP} == COMPOSITES
assert all(any(n % p == 0 and 2 <= n // p <= 20 for p in range(2, 21)) for n in COMPOSITES)
assert len(COMPOSITES) == 27

ALT = ("Left: a grid of 7 by 7 cells, columns x_1 = 0 to 6 and rows x_2 = 0 to 6, each holding (x_1 + 2)(x_2 + 2), "
       "from 4 in the corner to 64. Right: the numbers 1 to 40 in four rows of ten. The cells of the 27 composites, "
       "4, 6, 8, 9, 10 and so on, are filled; the primes and 1 are empty.")

S = 0.5
X0, R = 4.6, 0.55


@figure("f5-mrdp-examples", size=(FULL, 2.2), alt=ALT)
def examples(c):
    for x1 in range(G + 1):
        for x2 in range(G + 1):
            x, y = x1 * S, x2 * S
            c.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.3,
                   fill=tint("accent", 0.85))
            c.label((x + S / 2, y + S / 2), str((x1 + 2) * (x2 + 2)), pos="center", size="scriptsize")
    for k in range(G + 1):
        c.label((k * S + S / 2, 0), str(k), pos="below", size="scriptsize", color="muted")
        c.label((0, k * S + S / 2), str(k), pos="left", size="scriptsize", color="muted")
    c.label(((G + 1) * S / 2, -0.45), "x_1", pos="below", size="footnotesize")
    c.label((-0.45, (G + 1) * S / 2), "x_2", pos="left", size="footnotesize")
    for n in range(1, TOP + 1):
        row, col = (n - 1) // 10, (n - 1) % 10
        x, y = X0 + col * R, 2.9 - row * R
        fill = tint("accent", 0.6) if n in COMPOSITES else "white"
        c.path([(x, y), (x + R, y), (x + R, y + R), (x, y + R)], closed=True, color="muted", width=0.3, fill=fill)
        c.label((x + R / 2, y + R / 2), str(n), pos="center", size="scriptsize")
    c.label((X0 + 5 * R, 2.9 - 3 * R), r"\text{filled: } (x_1 + 2)(x_2 + 2) \text{ with } x_1, x_2 \le 18",
            pos="below", size="scriptsize", color="muted")
