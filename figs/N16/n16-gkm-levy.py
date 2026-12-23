"""N16, Chapter 6, fig:gkm-levy. The quotient (log q_n)/n for pi, for e and for ten random numbers.

The digits of pi come from 1100 decimals and the digits of the random numbers from 1200 random decimals (seeds 1 to
10), all with whole numbers. The digits of e are 1, 2, 1, 1, 4, 1, 1, 6, 1, ... The program asserts the value 1.1778
for pi at n = 1000, that each random number ends within 0.06 of pi^2/(12 log 2), and that e ends above 2.
"""

import math
import random

from mhb.figlib import FULL, figure


def pi_fraction(n):
    """The first n decimals of pi after the point, by the formula of Machin with a guard of 20 decimals."""
    one = 10 ** (n + 20)

    def arc_cot(k):
        total = term = one // k
        j, sign = 1, -1
        while term:
            term //= k * k
            total += sign * (term // (2 * j + 1))
            j, sign = j + 1, -sign
        return total

    return 4 * (4 * arc_cot(5) - arc_cot(239)) // 10 ** 20 - 3 * 10 ** n


def digits(a, d):
    """The continued fraction digits that all irrational x with a/d < x < (a + 1)/d have in common."""
    u, v, w, z, out = a, d, a + 1, d, []
    while u > 0:
        k = z // w
        if (v - 1) // u != k:
            break
        out.append(k)
        u, v, w, z = z - k * w, w, v - k * u, u
    return out


def growth(ds):
    """The list of (log q_n)/n for the digits ds."""
    q0, q1, out = 0, 1, []
    for n, a in enumerate(ds, 1):
        q0, q1 = q1, a * q1 + q0
        out.append(math.log(q1) / n)
    return out


N, FIRST = 1000, 20
LEVY = math.pi ** 2 / (12 * math.log(2))
PIS = growth(digits(pi_fraction(1100), 10 ** 1100)[:N])
ES = growth([a for j in range(1, N) for a in (1, 2 * j, 1)][:N])
RANDOM = [growth(digits(random.Random(s).randrange(10 ** 1200), 10 ** 1200)[:N]) for s in range(1, 11)]
assert abs(PIS[-1] - 1.1778) < 5e-5 and 2 < ES[-1] < 2.1
assert all(len(r) == N and abs(r[-1] - LEVY) < 0.06 for r in RANDOM)

ALT = ("Twelve curves against n from 20 to 1000. The thick curve of pi and ten thin curves come close to a level line "
       "at 1.19. The dashed curve of e rises to 2.07.")


@figure("n16-gkm-levy", size=(FULL * 0.88, 2.6), aspect="auto", alt=ALT)
def levy(c):
    c.axes(0, 1050, 0.8, 2.2, xlabel="n", ylabel=r"\tfrac1n \log q_n", xticks=[200, 400, 600, 800, 1000],
           yticks=[1, 1.5, 2], origin=(0, 0.8), over=0.0)

    def draw(vals, **kw):
        pts = [(n, vals[n - 1]) for n in range(FIRST, N + 1, 4)]
        assert all(0.8 < y < 2.2 for _, y in pts), (min(pts, key=lambda p: p[1]), max(pts, key=lambda p: p[1]))
        c.polyline(pts, **kw)

    for r in RANDOM:
        draw(r, color="muted", width=0.35)
    c.segment((0, LEVY), (N, LEVY), color="ink", width=0.8)
    draw(PIS, color="accent", width=1.4)
    draw(ES, color="ink", width=1.0, dash="dashed")
    c.label((640, ES[639]), "e", pos="above left", size="footnotesize")
    c.label((400, 1.12), r"\pi", pos="below", size="footnotesize", color="accent", gap=2)
    c.label((N, LEVY), "1.1866", pos="right", size="scriptsize", gap=3)
