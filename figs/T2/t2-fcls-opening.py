"""T2, Chapter 6, fig:fcls-opening. The class numbers of Q(sqrt d) for the squarefree d with |d| <= 200.

The program counts reduced forms for d < 0. For d > 0 it counts the cycles of reduced forms, and it halves the number
when the principal form and its negative lie in different cycles, because then no unit has the norm -1. It checks the
122 imaginary and 121 real fields, the values of the table of Section 6.1 and the largest values.
"""

import math

from mhb.figlib import FULL, figure


def disc(d):
    return d if d % 4 == 1 else 4 * d


def imaginary(n):                                     # the number of reduced forms of discriminant -n
    count, b = 0, n % 2
    while 3 * b * b <= n:
        m = (b * b + n) // 4
        for a in range(max(b, 1), math.isqrt(m) + 1):
            if m % a == 0:
                count += 1 if b == 0 or a == b or a * a == m else 2
        b += 2
    return count


def real(D):
    r = math.isqrt(D)

    def step(f):                                      # the next reduced form (c, b', .) with b' = -b mod 2c
        _, b, c = f
        k = 2 * abs(c)
        x = r - (r + b) % k
        return c, x, (x * x - D) // (4 * c)

    forms = set()
    for b in range(1, r + 1):
        if (D - b * b) % 4:
            continue
        m = (D - b * b) // 4
        for a in range(1, m + 1):
            if m % a == 0 and r - b < 2 * a <= r + b:
                forms |= {(a, b, -m // a), (-a, b, m // a)}
    cycles, left = [], set(forms)
    while left:
        f, cyc = next(iter(left)), set()
        while f not in cyc:
            assert f in forms
            cyc.add(f)
            f = step(f)
        cycles.append(cyc)
        left -= cyc
    b = r if (r - D) % 2 == 0 else r - 1
    one = (1, b, (b * b - D) // 4)
    home = next(c for c in cycles if one in c)
    minus = next(c for c in cycles if any(f[0] == -1 for f in c))
    return len(cycles) if home is minus else len(cycles) // 2


H = {d: real(disc(d)) if d > 0 else imaginary(-disc(d)) for d in range(-200, 201)
     if d not in (0, 1) and all(d % (q * q) for q in range(2, 15))}
NEG, POS = {d: h for d, h in H.items() if d < 0}, {d: h for d, h in H.items() if d > 0}
assert len(NEG) == 122 and len(POS) == 121
assert max(NEG.values()) == 20 and [d for d in NEG if NEG[d] == 20] == [-194]
assert sorted(set(POS.values())) == [1, 2, 3, 4] and list(POS.values()).count(1) == 68
assert [d for d in POS if POS[d] == 3] == [79, 142] and [d for d in POS if POS[d] == 4] == [82, 130, 145, 170, 195]
assert [H[-d] for d in (5, 14, 23, 26, 41, 47)] == [2, 4, 3, 6, 8, 5] and [H[d] for d in (10, 15, 34, 42)] == [2] * 4

ALT = ("Thin bars over and under a horizontal axis from 0 to 200. The bars above it have the heights 1 to 4, and most "
       "have the height 1. The bars below it are longer and irregular. They reach down to 20 at 194, and the short "
       "ones of length 1 end at 163.")


@figure("t2-fcls-opening", size=(FULL, 2.9), alt=ALT, aspect="auto")
def plot(c):
    c.segment((0, 0), (202, 0), color="ink", width=0.5)
    c.segment((0, -20.5), (0, 5), color="ink", width=0.5)
    for d, h in H.items():
        c.segment((abs(d), 0), (abs(d), h if d > 0 else -h), color="accent" if d < 0 else "ink", width=1.1)
    for y in (4, -5, -10, -15, -20):
        c.tick((0, y), (1, 0))
        c.label((0, y), str(abs(y)), pos="left", size="footnotesize")
    for x in (50, 100, 150, 200):
        c.tick((x, -21.5), (0, 1))
        c.label((x, -21.5), str(x), pos="below", size="footnotesize")
    c.segment((0, -21.5), (202, -21.5), color="muted", width=0.4)
    c.label((202, -21.5), r"\lvert d \rvert", pos="right", size="footnotesize")
    c.label((0, 5), "h", pos="above", size="footnotesize")
    c.text((202, 2.2), "real", pos="right", size="footnotesize")
    c.text((202, -8), "imaginary", pos="right", color="accent", size="footnotesize")
