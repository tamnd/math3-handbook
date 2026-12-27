"""F13, Chapter 5, fig:ptot-fast. The value F_3(1) as two applications of F_2, and each of them as applications of F_1.
"""

from mhb.figlib import FULL, figure


def f(k, n):
    """F_k(n) of eq:ptot-fast."""
    if k == 0:
        return n + 1
    for _ in range(n + 1):
        n = f(k - 1, n) if k > 1 else n
    return n if k > 1 else 2 * n + 1


def chain(k, n):
    """The numbers n, F_k(n), F_k(F_k(n)), ... whose last one is F_{k+1}(n)."""
    out = [n]
    for _ in range(n + 1):
        out.append(f(k, out[-1]))
    return out


UPPER, LEFT, RIGHT = chain(2, 1), chain(1, 1), chain(1, 7)
assert UPPER == [1, 7, 2047] and LEFT == [1, 3, 7] and RIGHT == [7, 15, 31, 63, 127, 255, 511, 1023, 2047]
assert f(1, 5) == 11 and f(2, 5) == 383 and f(3, 1) == 2047

HI = 1.45
ALT = ("Two rows of numbers with arrows. The upper row has 1, 7 and 2047, and its two arrows are applications of F 2. The lower "
       "row has two parts. Under the first arrow stand 1, 3 and 7, with two arrows for F 1. Under the second arrow stand 7, "
       "15, 31, 63, 127, 255, 511, 1023 and 2047, with eight arrows for F 1. Thin lines join equal numbers of the two rows at "
       "the ends of the parts.")


@figure("f13-ptot-fast", size=(FULL, HI), alt=ALT)
def fast(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    hi, lo, step, x1, x2 = 2.9, 0.85, 1.12, 0.3, 3.85
    left = [x1 + step * k for k in range(3)]
    right = [x2 + step * k for k in range(9)]
    up = [left[0], (left[-1] + right[0]) / 2, right[-1]]

    def row(xs, y, vals, name, color, size):
        for x, v in zip(xs, vals):
            c.label((x, y), str(v), pos="center", size=size, color=color)
        for (a, u), (b, v) in zip(zip(xs, vals), list(zip(xs, vals))[1:]):
            p, q = a + 0.08 + 0.09 * len(str(u)), b - 0.08 - 0.09 * len(str(v))
            c.arrow((p, y), (q, y), color=color, width=0.8 if color == "ink" else 1.2)
            c.label(((p + q) / 2, y + 0.27), name, pos="center", size="footnotesize", color=color)

    row(up, hi, UPPER, "F_2", "accent", "normalsize")
    row(left, lo, LEFT, "F_1", "ink", "small")
    row(right, lo, RIGHT, "F_1", "ink", "small")
    for a, b in ((up[0], left[0]), (up[1], left[-1]), (up[1], right[0]), (up[2], right[-1])):
        c.segment((a, hi - 0.25), (b, lo + 0.28), color="muted", width=0.4, dash="dashed")
    c.brace((left[-1] + 0.15, lo - 0.3), (left[0] - 0.15, lo - 0.3), "", amplitude=3)
    c.text((left[1], lo - 0.68), "2 times", size="footnotesize")
    c.brace((right[-1] + 0.3, lo - 0.3), (right[0] - 0.15, lo - 0.3), "", amplitude=3)
    c.text((right[4], lo - 0.68), "8 times", size="footnotesize")
