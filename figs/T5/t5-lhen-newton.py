"""T5, Chapter 3, fig:lhen-newton. The number of correct digits of the Newton steps for x^3 + x^2 - 2x + 8 over Z_2.

The steps are computed with fractions. The program compares the order at 2 of a_n - xi with the promise
v(f'(a)) + 2^n (v(f(a)) - 2 v(f'(a))).
"""

from fractions import Fraction as F
from math import log2

from mhb.figlib import FULL, figure

BITS = 160
Q = 2 ** BITS


def P(x):
    return x ** 3 + x ** 2 - 2 * x + 8


def dP(x):
    return 3 * x ** 2 + 2 * x - 2


def v(x):
    x = F(x)
    k, a, b = 0, x.numerator, x.denominator
    while a % 2 == 0:
        a, k = a // 2, k + 1
    while b % 2 == 0:
        b, k = b // 2, k - 1
    return k


def data(a):
    seq = [F(a)]
    for _ in range(7):
        x = seq[-1]
        y = x - P(x) / dP(x)
        seq.append(F(y.numerator * pow(y.denominator, -1, Q) % Q))
    xi = seq[-1]
    assert v(P(xi)) >= 100
    exact = [v(x - xi) for x in seq[:5]]
    s, t = v(dP(F(a))), v(P(F(a))) - 2 * v(dP(F(a)))
    return exact, [s + 2 ** n * t for n in range(5)]


DATA = {a: data(a) for a in (0, 1, 2)}
assert DATA[0] == ([2, 3, 5, 9, 17], [2, 3, 5, 9, 17])
assert DATA[1] == ([3, 8, 18, 38, 78], [3, 6, 12, 24, 48])
assert DATA[2] == ([3, 5, 9, 17, 33], [3, 5, 9, 17, 33])

ALT = ("Three diagrams for the starts 0, 1 and 2, with the step n from 0 to 4 and the number of correct digits on a "
       f"logarithmic scale. For 0 the numbers are {', '.join(map(str, DATA[0][0]))}, for 2 they are "
       f"{', '.join(map(str, DATA[2][0]))}, and both agree with the promise. For 1 they are "
       f"{', '.join(map(str, DATA[1][0]))}, above the promise {', '.join(map(str, DATA[1][1]))}.")


@figure("t5-lhen-newton", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.3, 16.9, -0.2, 7.75)
    for k, a in enumerate((0, 1, 2)):
        x0 = 6.0 * k
        exact, promise = DATA[a]
        for e in range(1, 7):
            c.segment((x0 - 0.3, e), (x0 + 4.4, e), color="light", width=0.5)
            if not k:
                c.label((x0 - 0.45, e), str(2 ** e), pos="left", size="scriptsize", color="muted")
        c.segment((x0 - 0.3, 0.6), (x0 + 4.4, 0.6), color="ink", width=0.5)
        c.polyline([(x0 + n, log2(d)) for n, d in enumerate(exact)], color="accent", width=0.9)
        for n in range(5):
            c.label((x0 + n, 0.5), str(n), pos="below", size="scriptsize", color="muted")
            c.point((x0 + n, log2(promise[n])), hollow=True, color="series2", r=3.6)
            c.point((x0 + n, log2(exact[n])), color="accent", r=1.8)
        c.label((x0 + 2.0, 7.2), rf"a = {a}", pos="center", size="footnotesize")
