"""T5, Chapter 6, fig:lunr-opening. The seven quadratic extensions of Q_2 with e, f and the order of the discriminant.

The minimal polynomial is x^2 - x + (1 - d)/4 for d = 5, (x - 1)^2 - d for d = 3 and 7, and x^2 - d for even d. The
program computes the order of the discriminant at 2.
"""

from mhb.figlib import FULL, figure, tint


def order(n):
    k = 0
    while n % 2 == 0:
        n, k = n // 2, k + 1
    return k


def disc(d):
    if d % 4 == 1:
        return 1 - (1 - d)
    if d % 4 == 3:
        return 4 - 4 * (1 - d)
    return 4 * d


FIELDS = [5, 3, 7, 2, 6, 10, 14]
ORDERS = [order(disc(d)) for d in FIELDS]
assert ORDERS == [0, 2, 2, 3, 3, 3, 3]
W, GAP = 1.5, 0.22
X = [0.0 if d == 5 else 0.75 + j * (W + GAP) for j, d in enumerate(FIELDS)]
BASE = (X[0] + X[-1] + W) / 2

ALT = ("Seven boxes in a row over the box Q_2, with a line from each to Q_2. The boxes are the fields Q_2(sqrt d) "
       "for d = 5, 3, 7, 2, 6, 10, 14. The box for 5 is shaded and has e = 1, f = 2 and the number 0. The other "
       "six have e = 2, f = 1, with the number 2 for 3 and 7, and the number 3 for 2, 6, 10 and 14.")


@figure("t5-lunr-opening", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.2, X[-1] + W + 0.2, -0.75, 3.65)
    for x, d, o in zip(X, FIELDS, ORDERS):
        flat = d == 5
        c.segment((BASE, 0.25), (x + W / 2, 1.35), color="accent" if flat else "muted", width=1.2 if flat else 0.7)
        c.label((x + W / 2, 1.62), str(o), pos="center", size="footnotesize", color="accent" if flat else "ink", gap=0)
        c.polygon([(x, 1.95), (x + W, 1.95), (x + W, 2.75), (x, 2.75)], color="accent" if flat else "ink", width=0.9,
                  fill=tint("accent", 0.75) if flat else None)
        c.label((x + W / 2, 2.35), rf"\mathbb{{Q}}_2(\sqrt{{{d}}})", pos="center", size="scriptsize", gap=0)
    c.label((X[0] + W / 2, 3.15), "e = 1, f = 2", pos="center", size="scriptsize", color="accent", gap=0)
    c.brace((X[1], 2.87), (X[-1] + W, 2.87), "e = 2, f = 1", size="scriptsize")
    c.label((BASE, -0.12), r"\mathbb{Q}_2", pos="center", size="small", gap=0)
