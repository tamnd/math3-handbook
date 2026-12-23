"""T5, Chapter 10, fig:lpos-zeta. The zeros of all L-functions L(u, g) over F_3 for monic squarefree g of degree 3 and 5.

The coefficients come from the symbols (g/a) for monic a, computed with the reciprocity law and the Euclidean algorithm.
"""

import cmath
import itertools
import math

from mhb.figlib import FULL, figure


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def mod(a, b):
    a = trim(x % 3 for x in a)
    while len(a) >= len(b):
        s, k = a[-1] * b[-1] % 3, len(a) - len(b)
        for i, x in enumerate(b):
            a[i + k] = (a[i + k] - s * x) % 3
        a = trim(a)
    return a


def gcd(a, b):
    while b:
        a, b = b, mod(a, b)
    return a


def symbol(g, a):
    """The Jacobi symbol (g/a) for a monic a. The square of each constant c != 0 is 1, so c is its own inverse."""
    s, g = 1, mod(g, a)
    while len(a) > 1:
        if not g:
            return 0
        m, n = len(g) - 1, len(a) - 1
        if g[-1] == 2:
            s, g = s * (-1) ** n, [2 * x % 3 for x in g]
        if m * n % 2:
            s = -s
        a, g = g, mod(a, g)
    return s


def monic(n):
    return [[*c, 1] for c in itertools.product(range(3), repeat=n)]


def functions(n):
    """The set of the coefficient lists of L(u, g) and the number of the g."""
    lists, count = set(), 0
    small = [monic(d) for d in range(n)]
    for g in monic(n):
        derivative = trim([i * x % 3 for i, x in enumerate(g)][1:])
        if derivative and len(gcd(g, derivative)) == 1:
            count += 1
            lists.add(tuple(sum(symbol(g, a) for a in small[d]) for d in range(n)))
    return lists, count


def quadratic(b, c):
    """The roots of x^2 + bx + c."""
    root = cmath.sqrt(b * b - 4 * c)
    return [(-b + root) / 2, (-b - root) / 2]


def zeros(coefficients):
    if len(coefficients) == 3:
        _, a, b = coefficients
        assert b == 3
        return quadratic(a / 3, 1 / 3)
    _, a, b, a3, a4 = coefficients
    assert a3 == 3 * a and a4 == 9
    # With s = u + 1/(3u) the equation is 9 s^2 + 3 a s + b - 6 = 0.
    return [u for s in quadratic(a / 3, (b - 6) / 9) for u in quadratic(-s, 1 / 3)]


CUBIC, QUINTIC = functions(3), functions(5)
assert CUBIC[1] == 18 and QUINTIC[1] == 162 and len(QUINTIC[0]) == 32
R = 3 ** -0.5
PANELS = []
for lists, _ in (CUBIC, QUINTIC):
    points = {}
    for coefficients in lists:
        for u in zeros(coefficients):
            assert abs(abs(u) - R) < 1e-6
            value = sum(x * u ** k for k, x in enumerate(coefficients))
            assert abs(value) < 1e-6
            points[round(1000 * u.real), round(1000 * u.imag)] = u
    PANELS.append(list(points.values()))
assert len(PANELS[0]) == 2 * len(CUBIC[0])

ALT = (f"Two complex planes, each with a dotted circle of radius 1 and a full circle of radius 0.577. On the left there "
       f"are {len(PANELS[0])} points on the inner circle, and on the right there are {len(PANELS[1])}. Both sets are "
       "symmetric to the real axis. No point lies off the circle.")


@figure("t5-lpos-zeta", size=(FULL, 2.6), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.25, 4.05, -1.3, 1.25)
    for x0, points in zip((0.0, 2.8), PANELS):
        c.segment((x0 - 1.2, 0), (x0 + 1.2, 0), color="light", width=0.5)
        c.segment((x0, -1.2), (x0, 1.2), color="light", width=0.5)
        c.circle((x0, 0), 1.0, color="muted", width=0.6, dash="dotted")
        c.circle((x0, 0), R, color="ink", width=0.6)
        for u in points:
            c.point((x0 + u.real, u.imag), color="accent", r=1.5)
        c.label((x0 + 1.0, -0.1), "1", pos="right", size="scriptsize", color="muted", gap=1.5)
        c.label((x0 + R * math.cos(0.0) + 0.02, -0.1), r"3^{-1/2}", pos="right", size="tiny", color="muted", gap=0.5)
