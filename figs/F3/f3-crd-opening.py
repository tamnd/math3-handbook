"""F3, Chapter 6, fig:crd-opening. The canonical order of omega x omega on the square 5 x 5.

The pairs are listed square by square: first the pairs with max(x, y) = 0, then those with max(x, y) = 1, and so on.
Inside one shell the pairs with first coordinate below m come first, in the column y = m, and then the row x = m. The
program computes the order with the rule of alg:crd-canonical-order and checks that each square n x n takes exactly
the first n^2 places.
"""

from mhb.figlib import FULL, figure, tint

N = 5


def place(x, y):
    m = max(x, y)
    return m * m + x if x < m else m * m + m + y


ORDER = sorted(((x, y) for x in range(N) for y in range(N)), key=lambda p: place(*p))
assert [place(*p) for p in ORDER] == list(range(N * N))
for n in range(1, N + 1):
    assert {place(x, y) for x in range(n) for y in range(n)} == set(range(n * n))

ALT = ("A grid of 25 dots for the pairs (x, y) with x and y from 0 to 4, x to the right and y upward. A path in the accent "
       "colour joins the dots in the canonical order, and each dot carries its place, from 0 at the corner to 24. Light "
       "squares mark the shells: the path fills the square 1 x 1, then 2 x 2, then 3 x 3, and so on, before it leaves "
       "each square.")


@figure("f3-crd-opening", size=(FULL * 0.55, 2.6), alt=ALT)
def opening(c):
    for n in range(1, N + 1):
        c.rounded_rect(-0.35, -0.35, n - 0.65, n - 0.65, 0.08, color="muted", width=0.4,
                       fill=tint("accent", 0.97 - 0.02 * (N - n)) if n == 1 else None)
    c.path([(x, y) for x, y in ORDER], color="accent", width=0.8)
    for x, y in ORDER:
        c.point((x, y), r=1.6)
        # the line from 19 to 20 passes above right of 15, so that one goes below left
        side = "below left" if place(x, y) == 15 else "above right"
        c.label((x, y), str(place(x, y)), pos=side, size="scriptsize", gap=1.2)
    for i in range(N):
        c.label((i, -0.35), str(i), pos="below", size="footnotesize")
        c.label((-0.35, i), str(i), pos="left", size="footnotesize")
    c.label((N - 0.6, -0.55), "x", pos="right", size="footnotesize")
    c.label((-0.55, N - 0.6), "y", pos="above", size="footnotesize")
