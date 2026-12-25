"""T2, Chapter 8, fig:qfld-class-numbers. The class numbers h(d) of the fundamental d with -1000 < d < 0.

The program counts reduced forms. It checks that there are 305 such d, that h = 1 for nine and h = 2 for eighteen of
them, and that the largest value is 36, at d = -959.
"""

import math

from mhb.figlib import FULL, figure


def squarefree(m):
    return all(m % (q * q) for q in range(2, int(m ** 0.5) + 1))


def fundamental(n):                                    # is -n a fundamental discriminant?
    return (n % 4 == 3 and squarefree(n)) or (n % 4 == 0 and (-n // 4) % 4 in (2, 3) and squarefree(n // 4))


def h(n):
    count, b = 0, n % 2
    while 3 * b * b <= n:
        m = (b * b + n) // 4
        for a in range(max(b, 1), int(m ** 0.5) + 1):
            if m % a == 0:
                count += 1 if b == 0 or a == b or a * a == m else 2
        b += 2
    return count


H = {n: h(n) for n in range(3, 1000) if fundamental(n)}
ONE, TWO = [n for n in H if H[n] == 1], [n for n in H if H[n] == 2]
assert len(H) == 305 and len(TWO) == 18
assert ONE == [3, 4, 7, 8, 11, 19, 43, 67, 163]
assert max(H.values()) == 36 and H[959] == 36 and H[23] == 3 and H[56] == 4

ALT = ("Points over the axis of the absolute value of d from 0 to 1000. The heights are the class numbers, from 1 to 36. "
       "They spread widely and grow in general, and most of them lie under the curve of the square root. Nine large "
       "points lie at the height 1, the last at 163, and eighteen at the height 2, the last at 427.")
assert max(TWO) == 427


@figure("t2-qfld-class-numbers", size=(FULL, 3.0), alt=ALT, aspect="auto")
def plot(c):
    s = 0.04
    c.axes(0, 40, 0, 36, xlabel=r"\lvert d \rvert", ylabel="h(d)", xticks=(8, 16, 24, 32, 40),
           xticklabels=("200", "400", "600", "800", "1000"), yticks=(10, 20, 30), over=1.2)
    c.function(lambda x: math.sqrt(x / s), 0, 40, color="muted", width=0.9)
    for n, v in H.items():
        big = v <= 2
        c.point((n * s, v), color="accent" if big else "ink", r=2.0 if big else 1.0)
    c.label((40, math.sqrt(1000)), r"\sqrt{\lvert d \rvert}", pos="right", color="muted", size="footnotesize")
