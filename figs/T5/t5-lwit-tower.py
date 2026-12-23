"""T5, Chapter 9, fig:lwit-tower. The cyclic extension of degree 4 of F_2((t)) with F(y) = y + (1/t, 0)."""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

# an element of F_2[y_0, y_1] modulo y_0^2 = y_0 + u and y_1^2 = y_1 + u y_0 with u = 1/t: a set of (i, j, k), y_0^i y_1^j u^k


def mul(f, g):
    r = set()
    for a in f:
        for b in g:
            todo = [tuple(x + y for x, y in zip(a, b))]
            while todo:
                i, j, k = todo.pop()
                if j > 1:
                    todo += [(i, j - 1, k), (i + 1, j - 2, k + 1)]
                elif i > 1:
                    todo += [(i - 1, j, k), (i - 2, j, k + 1)]
                else:
                    r ^= {(i, j, k)}
    return r


ONE, Y0, Y1, U = {(0, 0, 0)}, {(1, 0, 0)}, {(0, 1, 0)}, {(0, 0, 1)}


def sigma(f):
    """The automorphism with y_0 -> y_0 + 1 and y_1 -> y_1 + y_0."""
    r = set()
    for i, j, k in f:
        t = {(0, 0, k)}
        t = mul(t, Y0 ^ ONE) if i else t
        r ^= mul(t, Y1 ^ Y0) if j else t
    return r


Z0, Z1 = sigma(Y0), sigma(Y1)
assert mul(Z0, Z0) == Z0 ^ U and mul(Z1, Z1) == Z1 ^ mul(U, Z0)  # sigma respects both equations
assert sigma(Z0) == Y0 and sigma(Z1) == Y1 ^ ONE  # sigma^2
V0 = Fraction(-1, 2)
V1 = (-1 + V0) / 2
assert V1 == Fraction(-3, 4) and 1 + V1 == Fraction(1, 4)

ALT = ("Three boxes from bottom to top: K = F_2((t)), K(y_0), and L = K(y_0, y_1). Both steps have the degree 2. The "
       "lower step has the equation y_0^2 + y_0 = 1/t, the upper one y_1^2 + y_1 = y_0/t. A table on the right says that "
       f"sigma maps y_0 to y_0 + 1 and y_1 to y_1 + y_0, that sigma^2 maps y_0 to y_0 and y_1 to y_1 + 1, and that the "
       f"valuations are {V0} and {V1}.")


@figure("t5-lwit-tower", size=(0.9 * FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.75, 15.2, -0.6, 5.0)
    y = [0.0, 2.2, 4.4]
    for v, name in zip(y, (r"K = \mathbb{F}_2((t))", "K(y_0)", "L = K(y_0, y_1)")):
        c.rounded_rect(-1.65, v - 0.4, 1.65, v + 0.4, 0.15, color="accent", width=1.0, fill=tint("accent", 0.8))
        c.label((0, v), name, pos="center", size="footnotesize")
    for a, b, eq in ((y[0], y[1], "y_0^2 + y_0 = t^{-1}"), (y[1], y[2], "y_1^2 + y_1 = t^{-1}y_0")):
        c.segment((0, a + 0.5), (0, b - 0.5), color="ink", width=1.2)
        c.label((-0.15, (a + b) / 2), "2", pos="left", size="scriptsize")
        c.label((0.3, (a + b) / 2), eq, pos="right", size="footnotesize")
    cols = (7.6, 10.4, 13.4)
    c.segment((6.9, 3.35), (15.0, 3.35), color="ink", width=0.8)
    c.segment((8.4, 0.3), (8.4, 4.1), color="muted", width=0.6)
    for x, h in zip(cols[1:], ("y_0", "y_1")):
        c.label((x, 3.75), h, pos="center", size="footnotesize")
    for v, row in ((2.75, (r"\sigma", "y_0 + 1", "y_1 + y_0")), (1.75, (r"\sigma^2", "y_0", "y_1 + 1")),
                   (0.75, ("v", r"-\frac{1}{2}", r"-\frac{3}{4}"))):
        for x, q in zip(cols, row):
            c.label((x, v), q, pos="center", size="footnotesize")
