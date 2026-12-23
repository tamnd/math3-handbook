"""T5, Chapter 1, fig:labs-tree. The discs of the 3-adic integers down to radius 1/27, and the path of 1/4.

The digits of 1/4 are computed from its classes modulo 3, 9 and 27.
"""

from mhb.figlib import FULL, figure

X = [pow(4, -1, 3 ** k) if k else 0 for k in range(4)]
assert X == [0, 1, 7, 7]
DIGITS = [X[3] // 3 ** i % 3 for i in range(3)]
assert DIGITS == [1, 2, 0]
assert [pow(4, -1, 3 ** k) for k in (4, 5)] == [61, 61] and 61 == 7 + 2 * 27


def order(k):
    """The classes modulo 3^k from left to right: the first digit first."""
    return [0] if k == 0 else [a + 3 ** (k - 1) * d for a in order(k - 1) for d in range(3)]


assert order(2) == [0, 3, 6, 1, 4, 7, 2, 5, 8]
ALT = ("A tree with four levels. The top node is all of the 3-adic integers. Below it are the classes of 0, 1 and 2 "
       "modulo 3, then nine classes modulo 9, then 27 classes modulo 27. A thick path goes from the top along the "
       "digits 1, 2 and 0 through the classes of 1 modulo 3, 7 modulo 9 and 7 modulo 27.")


@figure("t5-labs-tree", size=(FULL, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-4.6, 27.2, -1.0, 6.6)
    ys = (6.0, 4.3, 2.4, 0.5)

    def at(k, i):
        w = 27 / 3 ** k
        return ((i + 0.5) * w, ys[k])

    pos = [{a: at(k, i) for i, a in enumerate(order(k))} for k in range(4)]
    for k in range(3):
        for a in order(k):
            for d in range(3):
                b = a + 3 ** k * d
                p, q = pos[k][a], pos[k + 1][b]
                on = a == X[k] and b == X[k + 1]
                c.segment(p, q, color="accent" if on else "muted", width=2.0 if on else 0.6)
                if k < 2 or on:
                    m = 0.55 if k < 2 else 0.6
                    side = ("above left", "right", "above right")[d] if k == 0 else ("left", "right", "right")[d]
                    c.label((p[0] + m * (q[0] - p[0]), p[1] + m * (q[1] - p[1])), str(d), pos=side, size="scriptsize",
                            color="accent" if on else "muted", gap=5 if on else 2.5)
    for k in range(4):
        for a in order(k):
            on = a == X[k]
            c.point(pos[k][a], color="accent" if on else "ink", r=2.2 if on else (1.6 if k < 3 else 1.1))
        name = ("1", r"\tfrac13", r"\tfrac19", r"\tfrac{1}{27}")[k]
        c.text((-4.5, ys[k]), f"radius ${name}$", pos="right", size="footnotesize", color="muted", gap=0)
    c.label(pos[1][1], "1", pos="right", size="scriptsize", color="accent", gap=5)
    c.label(pos[2][7], "7", pos="right", size="scriptsize", color="accent", gap=4)
    c.label(pos[3][7], "7", pos="below", size="scriptsize", color="accent", gap=3)
