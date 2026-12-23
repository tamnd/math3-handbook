"""T5, Chapter 4, fig:lcdv-p-power. The level of u^3 against the level n of u for p = 3 and e = 4.

The program checks the rule with real units: K = Q_3(pi) with pi^4 = 3, elements as polynomials in pi with integer
coefficients modulo 3^8.
"""

from mhb.figlib import FULL, figure

E, Q = 4, 3 ** 8


def mul(a, b):
    r = [0] * 7
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return [(r[i] + 3 * (r[i + 4] if i < 3 else 0)) % Q for i in range(4)]


def level(a):
    best = 99
    for i, x in enumerate([a[0] - 1] + a[1:]):
        x, v = x % Q, 0
        while x and x % 3 == 0:
            x, v = x // 3, v + 1
        if x:
            best = min(best, 4 * v + i)
    return best


def one_plus(n):
    a = [1, 0, 0, 0]
    a[n % 4] += 3 ** (n // 4)
    return a


NS = range(1, 7)
RULE = [min(3 * n, n + E) for n in NS]
assert RULE == [3, 6, 7, 8, 9, 10]
for n, m in zip(NS, RULE):
    u = one_plus(n)
    assert level(u) == n
    w = level(mul(u, mul(u, u)))
    assert w == m or n == 2 and w >= m

ALT = ("A plot of the level of the cube of u against the level n of u, from 1 to 6. The dots have the heights "
       f"{', '.join(map(str, RULE))}. Up to n = 2 they lie on the steep line 3n, and from n = 2 on they lie on the line "
       "n + 4. At n = 2 an arrow points up.")


@figure("t5-lcdv-p-power", size=(FULL * 0.72, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.3, 7.9, -1.6, 12.2)
    for v in range(0, 13, 3):
        c.segment((0, v), (7, v), color="light", width=0.5)
        c.label((-0.15, v), str(v), pos="left", size="scriptsize", color="muted")
    c.segment((0, 0), (0, 12), color="ink", width=0.6)
    c.segment((0, 0), (7, 0), color="ink", width=0.6)
    c.segment((0, 0), (4, 12), color="muted", width=0.9, dash="dashed")
    c.segment((0, 4), (7, 11), color="muted", width=0.9, dash="dashed")
    c.polyline([(0, 0), (2, 6), (6.5, 10.5)], color="accent", width=1.4)
    c.arrow((2, 6.3), (2, 8.6), color="ink", width=1.1)
    for n, m in zip(NS, RULE):
        c.segment((n, 0), (n, 0.2), color="ink", width=0.6)
        c.label((n, -0.1), str(n), pos="below", size="scriptsize", color="muted")
        c.point((n, m), color="accent", r=2.6)
    c.label((4.05, 11.6), "3n", pos="right", size="footnotesize")
    c.label((7.05, 11.0), "n + 4", pos="below", size="footnotesize")
    c.label((7.2, 0), "n", pos="right", size="footnotesize")
