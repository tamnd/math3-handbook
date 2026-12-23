"""T5, Chapter 9, fig:lwit-ghost. Two Witt vectors over Z for p = 2, their sum, and the ghost components."""

from mhb.figlib import FULL, figure, tint


def ghost(x):
    """The values w_0, w_1, w_2 for p = 2."""
    return tuple(sum(2 ** i * x[i] ** (2 ** (n - i)) for i in range(n + 1)) for n in range(3))


def vector(u):
    """The vector with the ghost components u."""
    x = []
    for n in range(3):
        r = u[n] - sum(2 ** i * x[i] ** (2 ** (n - i)) for i in range(n))
        assert r % 2 ** n == 0
        x.append(r // 2 ** n)
    return tuple(x)


X, Y = (1, 1, 0), (1, 0, 1)
GX, GY = ghost(X), ghost(Y)
GS = tuple(a + b for a, b in zip(GX, GY))
S = vector(GS)
assert (GX, GY, GS, S) == ((1, 3, 3), (1, 1, 5), (2, 4, 8), (2, 0, -2))

ALT = (f"Three rows. Left the vectors x = {X}, y = {Y} and x + y = {S}. Arrows lead to the right, to the ghost "
       f"components {GX}, {GY} and {GS}. On the left the last row comes from S_0, S_1, S_2, on the right from sums "
       "in each place.")


@figure("t5-lwit-ghost", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.0, 13.6, -4.9, 1.3)
    c.label((1.2, 0.85), r"W(\mathbb{Z})", pos="center", size="footnotesize")
    c.label((9.6, 0.85), r"\mathbb{Z}^{\mathbb{N}}", pos="center", size="footnotesize")
    for y, name, left, right in ((-0.4, "x", X, GX), (-1.7, "y", Y, GY), (-3.9, "x + y", S, GS)):
        last = name == "x + y"
        c.label((-0.9, y), name, pos="left", size="footnotesize")
        for x0, row in ((0, left), (8.4, right)):
            for j, q in enumerate(row):
                x = x0 + 1.2 * j
                c.rounded_rect(x - 0.55, y - 0.45, x + 0.55, y + 0.45, 0.1, color="accent" if last else "ink",
                               width=0.8, fill=tint("accent", 0.75) if last else None)
                c.label((x, y), str(q), pos="center", size="footnotesize")
        c.arrow((3.5, y), (7.3, y), color="accent", width=1.0)
        c.label((5.4, y + 0.05), "w", pos="above", size="scriptsize", color="accent")
    for x in (1.2, 9.6):
        c.arrow((x, -2.25), (x, -3.35), color="ink", width=0.9)
    c.label((1.45, -2.8), "S_0, S_1, S_2", pos="right", size="scriptsize")
    c.label((9.85, -2.8), r"\text{sum in each place}", pos="right", size="scriptsize")
