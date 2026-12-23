"""T5, Chapter 7, fig:lrmg-subquotient. Lower and upper breaks of a subgroup and of a quotient of Gal(Q_2(zeta_8)/Q_2).

The program computes all breaks from the numbers i_G(sigma_a). For the quotient by H' = {1, sigma_7} it uses the formula
i(s) = (1/e') * (sum of i_G over the class s).
"""

import math

from mhb.figlib import FULL, figure

I = {a: math.gcd(a - 1, 8) for a in (3, 5, 7)}


def breaks(numbers):
    """Lower and upper breaks of a totally ramified extension with the given numbers i(sigma), sigma not 1."""
    order = [1 + sum(i >= u + 1 for i in numbers) for u in range(max(numbers) + 1)]
    low = [u for u in range(len(order) - 1) if order[u] > order[u + 1]]
    return low, [sum(order[1:u + 1]) / order[0] for u in low]


ROWS = [("H", breaks([I[5]])), ("G", breaks(list(I.values()))), ("G/H'", breaks([(I[3] + I[5]) // 2]))]
assert [r[1] for r in ROWS] == [([3], [3]), ([1, 3], [1, 2]), ([2], [2])]
WORDS = [r"L/\mathbb{Q}_2(i)", r"L/\mathbb{Q}_2", r"\mathbb{Q}_2(\sqrt{2})/\mathbb{Q}_2"]

ALT = ("Three rows with two number lines from 0 to 4 each, the lower numbering on the left and the upper numbering on "
       "the right. Top row, L over Q_2(i): a point at 3 on both lines. Middle row, L over Q_2: points at 1 and 3 on "
       "the left, at 1 and 2 on the right. Bottom row, Q_2(sqrt 2) over Q_2: a point at 2 on both lines. A dashed "
       "line joins the points 3 of the first two rows on the left, and another joins the points 2 of the last two "
       "rows on the right.")


@figure("t5-lrmg-subquotient", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-4.2, 11.0, -0.95, 5.65)
    left, right = 0.0, 6.0
    c.text((left + 2, 5.35), "lower breaks", pos="center", size="footnotesize", color="muted", gap=0)
    c.text((right + 2, 5.35), "upper breaks", pos="center", size="footnotesize", color="muted", gap=0)
    c.segment((left + 3, 4.2), (left + 3, 2.1), color="accent", width=0.9, dash="dashed")
    c.segment((right + 2, 2.1), (right + 2, 0), color="accent", width=0.9, dash="dashed")
    for k, (_, both) in enumerate(ROWS):
        y = 4.2 - 2.1 * k
        c.label((-0.9, y), WORDS[k], pos="left", size="footnotesize", gap=0)
        for x0, found in zip((left, right), both):
            c.segment((x0 - 0.3, y), (x0 + 4.4, y), color="ink", width=0.7)
            for u in range(5):
                c.tick((x0 + u, y))
                off = 0.3 if (k, x0, u) in ((0, left, 3), (1, right, 2)) else 0
                c.label((x0 + u + off, y - 0.55), str(u), pos="center", size="scriptsize",
                        color="ink" if u in found else "muted", gap=0)
            for u in found:
                c.point((x0 + u, y), color="accent", r=2.3)
