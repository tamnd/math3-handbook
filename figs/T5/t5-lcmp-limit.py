"""T5, Chapter 2, fig:lcmp-limit. The rings Z/3, Z/9, Z/27 as a tower, with the path of 1/4.

A class a modulo 3^n stands over the class a modulo 3^(n - 1). The program checks the three lifts of each class and the
classes 1, 7, 7 of 1/4 with the digits 1, 2, 0.
"""

from mhb.figlib import FULL, figure

PATH = [pow(4, -1, 3 ** n) for n in (1, 2, 3)]
assert PATH == [1, 7, 7]
DIGITS = [PATH[2] // 3 ** i % 3 for i in range(3)]
assert DIGITS == [1, 2, 0] and sum(d * 3 ** i for i, d in enumerate(DIGITS)) == 7


def place(a, n):
    """The digits of a, the lowest first, cut the interval [0, 27] in thirds again and again."""
    x, size = 0.0, 27.0
    for i in range(n):
        size /= 3
        x += (a // 3 ** i % 3) * size
    return x + size / 2


for n in (2, 3):
    for a in range(3 ** (n - 1)):
        lifts = [b for b in range(3 ** n) if b % 3 ** (n - 1) == a]
        assert len(lifts) == 3 and abs(sum(place(b, n) for b in lifts) / 3 - place(a, n - 1)) < 1e-9

ALT = ("A tree that grows upward. The lowest row has the classes 0, 1, 2 modulo 3. Over each class are its three "
       "lifts modulo 9, and over each of those three lifts modulo 27. The path 1, 7, 7 is marked.")


@figure("t5-lcmp-limit", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-4.2, 27.3, -0.6, 4.6)
    ys = [0, 1.6, 3.2]
    for n in (1, 2, 3):
        y = ys[n - 1]
        c.label((-0.3, y), rf"\mathbb{{Z}}/{3 ** n}", pos="left", size="footnotesize", gap=0)
        for a in range(3 ** n):
            on = PATH[n - 1] == a
            x = place(a, n)
            if n > 1:
                b = a % 3 ** (n - 1)
                hot = on and PATH[n - 2] == b
                c.segment((place(b, n - 1), ys[n - 2] + 0.3), (x, y - 0.27), color="accent" if hot else "muted",
                          width=1.2 if hot else 0.4)
            c.label((x, y), rf"\mathbf{{{a}}}" if on else str(a), pos="center",
                    size="scriptsize" if n == 3 else "small", color="accent" if on else "ink", gap=0)
    x = place(7, 3)
    c.segment((x, 3.5), (x, 4.05), color="accent", width=1.2, dash="dotted")
    c.label((x, 4.3), r"\frac14 \in \mathbb{Z}_3", pos="center", size="footnotesize", color="accent", gap=0)
    c.label((-0.3, 4.3), r"\vdots", pos="left", size="footnotesize", gap=0)
