"""T1, Chapter 9, fig:dio-conic-local. The conditions of Legendre's theorem for six equations ax^2 + by^2 + cz^2 = 0.

For each equation the program checks that a, b, c are squarefree and pairwise coprime, tests the sign condition
and whether -bc, -ca and -ab are squares modulo |a|, |b| and |c|, and searches 0 <= x, y, z <= 30 for a nonzero
solution. It asserts that a solution is found exactly when all four conditions hold.
"""

import itertools
import math

from mhb.figlib import FULL, figure

EQS = [(1, 1, -3), (1, 1, -5), (1, 2, -3), (3, 5, -7), (2, 3, -5), (1, 1, 1)]


def sqfree(n):
    n = abs(n)
    return all(n % (p * p) for p in range(2, 10))


def is_sq(r, m):
    m = abs(m)
    return m == 1 or any((x * x - r) % m == 0 for x in range(m))


def conds(a, b, c):
    sign = not (a > 0 and b > 0 and c > 0) and not (a < 0 and b < 0 and c < 0)
    return [sign, is_sq(-b * c, a), is_sq(-c * a, b), is_sq(-a * b, c)]


def search(a, b, c, B=30):
    for x, y, z in sorted(itertools.product(range(B + 1), repeat=3), key=lambda t: (max(t), t)):
        if (x, y, z) != (0, 0, 0) and a * x * x + b * y * y + c * z * z == 0 and math.gcd(math.gcd(x, y), z) == 1:
            return (x, y, z)
    return None


ROWS = []
for a, b, c in EQS:
    assert sqfree(a) and sqfree(b) and sqfree(c) and math.gcd(a, b) == math.gcd(b, c) == math.gcd(a, c) == 1
    k, s = conds(a, b, c), search(a, b, c)
    assert all(k) == (s is not None)
    ROWS.append(((a, b, c), k, s))


def eq(a, b, c):
    def t(k, v, first):
        s = "" if abs(k) == 1 else str(abs(k))
        sign = ("-" if k < 0 else "") if first else (" - " if k < 0 else " + ")
        return f"{sign}{s}{v}^2"
    return t(a, "x", True) + t(b, "y", False) + t(c, "z", False) + " = 0"


ALT = ("A table with six rows, one for each equation, and columns for the sign condition, the three conditions on "
       "-bc, -ca and -ab, and a solution. " + " ".join(
           f"{eq(*e)}: " + ", ".join("yes" if v else "no" for v in k) + f"; solution {s if s else 'none'}."
           for e, k, s in ROWS))


@figure("t1-dio-conic-local", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.2, 11.2, -0.4, 7.2)
    cols = [1.4, 4.2, 5.6, 7.0, 8.4, 10.1]
    heads = ["equation", "signs", r"$-bc$ mod $|a|$", r"$-ca$ mod $|b|$", r"$-ab$ mod $|c|$", "solution"]
    for x, h in zip(cols, heads):
        c.text((x, 6.8), h, size="scriptsize", color="muted")
    c.segment((0, 6.4), (11.0, 6.4), color="muted", width=0.4)
    for i, (e, k, s) in enumerate(ROWS):
        y = 5.8 - 1.05 * i
        c.label((cols[0], y), eq(*e), pos="center", size="scriptsize")
        for x, v in zip(cols[1:5], k):
            c.text((x, y), "yes" if v else "no", size="scriptsize", color="ink" if v else "accent")
        c.label((cols[5], y), f"({s[0]}, {s[1]}, {s[2]})" if s else r"\text{none}", pos="center",
                size="scriptsize")
