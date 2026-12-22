"""T2, Chapter 6, fig:fcls-growth. The class numbers of the imaginary quadratic fields with -1000 < d_K < 0.

The program counts reduced forms and checks that there are 305 fields, that the largest value is 36 at -959, the next
ones of the text, and that 84 of the class numbers are divisible by 3.
"""

import math

from mhb.figlib import FULL, figure


def squarefree(m):
    return all(m % (q * q) for q in range(2, math.isqrt(m) + 1))


def fundamental(n):                                    # is -n a fundamental discriminant?
    return (n % 4 == 3 and squarefree(n)) or (n % 4 == 0 and (-n // 4) % 4 in (2, 3) and squarefree(n // 4))


def h(n):
    count, b = 0, n % 2
    while 3 * b * b <= n:
        m = (b * b + n) // 4
        for a in range(max(b, 1), math.isqrt(m) + 1):
            if m % a == 0:
                count += 1 if b == 0 or a == b or a * a == m else 2
        b += 2
    return count


H = {n: h(n) for n in range(3, 1000) if fundamental(n)}
assert len(H) == 305 and sum(v % 3 == 0 for v in H.values()) == 84
assert sorted(((v, n) for n, v in H.items()), reverse=True)[:5] == [(36, 959), (33, 839), (32, 791), (31, 911),
                                                                         (31, 719)]
assert H[163] == 1

ALT = ("Points over the axis of the square root of the absolute value of the discriminant, from 0 to 32. The heights are "
       "class numbers from 1 to 36. The points fill a wedge that opens to the right, and nearly all lie under the "
       "diagonal line. The dark points, with heights 3, 6, 9 and so on, are spread over the whole wedge.")


@figure("t2-fcls-growth", size=(FULL * 0.9, 2.9), alt=ALT, aspect="auto")
def plot(c):
    c.axes(0, 32, 0, 37, xlabel=r"\sqrt{\lvert d_K \rvert}", ylabel="h_K", xticks=(10, 20, 30), yticks=(10, 20, 30),
           over=0.9)
    c.segment((0, 0), (32, 32), color="muted", width=0.7, dash="dashed")
    for n, v in H.items():
        if v % 3:
            c.point((math.sqrt(n), v), color="muted", hollow=True, r=1.1)
    for n, v in H.items():
        if v % 3 == 0:
            c.point((math.sqrt(n), v), color="ink", r=1.5)
    c.label((math.sqrt(959), 36), "-959", pos="left", size="footnotesize", gap=4)
    c.label((math.sqrt(163), 1), "-163", pos="above", size="footnotesize", gap=2, halo=True)
