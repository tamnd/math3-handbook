"""F5, Chapter 3, fig:prec-bounded. Bounded minimization as a scan from 0 up to the bound.

The next prime after 7 is mu y <= 7! + 1 [y > 7 and y prime]. The scan tests y = 0, 1, 2, ... in turn and stops at
the first y that passes, 11; the bound 7! + 1 = 5041 is never reached, but it guarantees that the scan ends, since
some prime divides 7! + 1 and every prime at most 7 divides 7!. The program runs the scan and checks the answer and
the bound.
"""

import math

from mhb.figlib import FULL, figure, tint


def prime(y):
    return y >= 2 and all(y % d for d in range(2, int(y ** 0.5) + 1))


BOUND = math.factorial(7) + 1
HIT = next(y for y in range(BOUND + 1) if y > 7 and prime(y))
assert HIT == 11 and BOUND == 5041
assert any(prime(p) and BOUND % p == 0 and p > 7 for p in range(2, BOUND + 1))

ALT = ("A row of cells for y = 0 to 13, then dots and a last cell 5041. The cells of the primes 2, 3, 5, 7 and 13 "
       "are shaded. A cross under each of the cells 0 to 10 marks that the test y > 7 and y prime fails there. Cell "
       "11 is filled more strongly, and an arrow points down to it from the words: first y > 7 that is prime.")


@figure("f5-prec-bounded", size=(FULL, 1.6), alt=ALT)
def bounded(c):
    c.view(-0.9, 6.6, -0.95, 0.75)
    cw = 0.38
    for y in range(14):
        x = y * cw
        fill = tint("accent", 0.55) if y == HIT else (tint("accent", 0.9) if prime(y) else None)
        c.path([(x, 0), (x + cw, 0), (x + cw, 0.38), (x, 0.38)], closed=True, color="muted",
               fill=fill, width=0.5)
        c.label((x + cw / 2, 0.19), str(y), pos="center", size="footnotesize",
                color="ink" if y <= HIT else "muted")
        if y < HIT:
            c.label((x + cw / 2, -0.15), r"\times", pos="center", size="scriptsize", color="muted")
    c.label((14 * cw + 0.3, 0.19), r"\cdots", pos="center")
    x = 14 * cw + 0.6
    c.path([(x, 0), (x + 0.6, 0), (x + 0.6, 0.38), (x, 0.38)], closed=True, color="muted", width=0.5)
    c.label((x + 0.3, 0.19), "5041", pos="center", size="footnotesize", color="muted")
    c.label((-0.1, 0.19), "y", pos="left", size="footnotesize")
    c.arrow((HIT * cw + cw / 2, 0.65), (HIT * cw + cw / 2, 0.42), color="accent")
    c.label((HIT * cw + cw / 2, 0.62), r"\text{first } y > 7 \text{ that is prime: } 11", pos="above",
            size="footnotesize", color="accent")
    c.label((2.5, -0.55), r"\mu y \le 7! + 1\, [\, y > 7 \wedge y \text{ prime} \,] = 11; \quad \text{shaded: primes;}"
            r" \quad \times\text{: the test fails}", pos="center", size="footnotesize")
