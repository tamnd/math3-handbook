"""T5, Chapter 7, fig:lrmg-orders. The order of G_u for three extensions.

The program gets the orders from the numbers i_G(sigma) for sigma not 1: G_u has the elements with i_G >= u + 1.
"""

import math

from mhb.figlib import FULL, figure


def cyclotomic(p, n):
    """The numbers i_G(sigma_a) = the largest power of p that divides a - 1, for a not 1 modulo p^n."""
    return [math.gcd(a - 1, p ** n) for a in range(2, p ** n) if a % p]


FIELDS = [(r"\mathbb{Q}_2(\zeta_8)", cyclotomic(2, 3)), (r"\mathbb{Q}_3(\zeta_9)", cyclotomic(3, 2)),
          (r"\mathbb{Q}_3(\sqrt[3]{3}, \zeta_3)", [1, 1, 1, 4, 4])]


def order(numbers, u):
    return 1 + sum(i >= u + 1 for i in numbers)


ORDERS = [[order(numbers, u) for u in range(5)] for _, numbers in FIELDS]
assert ORDERS == [[4, 4, 2, 2, 1], [6, 3, 3, 1, 1], [6, 3, 3, 3, 1]]

ALT = ("Three step functions of u from -1 to 4.5. For the first field the order is 4 up to 1, then 2 up to 3, then 1. "
       "For the second it is 6 up to 0, then 3 up to 2, then 1. For the third it is 6 up to 0, then 3 up to 3, then 1. "
       "Full points at the breaks show that the larger value holds there.")


@figure("t5-lrmg-orders", size=(FULL, 2.35), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.9, 19.0, -1.35, 7.7)
    for k, (name, numbers) in enumerate(FIELDS):
        x0 = 7.0 * k
        c.arrow((x0 - 1.2, 0), (x0 + 4.9, 0), color="ink", width=0.7)
        c.arrow((x0 - 1.2, 0), (x0 - 1.2, 6.9), color="ink", width=0.7)
        c.label((x0 + 4.95, -0.75), "u", pos="center", size="footnotesize", gap=0)
        for u in range(-1, 5):
            c.tick((x0 + u, 0))
            c.label((x0 + u, -0.75), str(u), pos="center", size="scriptsize", color="muted", gap=0)
        top = order(numbers, -1)
        for y in sorted({order(numbers, u) for u in range(-1, 5)}):
            c.tick((x0 - 1.2, y), direction=(1, 0))
            c.label((x0 - 1.35, y), str(y), pos="left", size="scriptsize", color="muted", gap=0)
        breaks = sorted({i - 1 for i in numbers})
        left, value = -1.0, top
        for b in [*breaks, 4.5]:
            c.segment((x0 + left, value), (x0 + b, value), color="accent", width=1.3)
            if b != 4.5:
                low = 1 + sum(i - 1 > b for i in numbers)
                c.segment((x0 + b, value), (x0 + b, low), color="muted", width=0.6, dash="dashed")
                c.point((x0 + b, value), color="accent")
                c.point((x0 + b, low), color="accent", hollow=True)
                left, value = b, low
        c.label((x0 + 1.9, 7.2), name, pos="center", size="footnotesize", gap=0)
