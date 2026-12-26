"""T8, Chapter 10, fig:dsun-pipeline. The bound for max(|a|, |b|) after each step of the solution of s^3 - 9st^2 - 2t^3 = 1.

The program checks the first bound with the constants of the text, and the last search with exact integers.
"""

import math

from mhb.figlib import figure, tint

# Matveev: B/mu < log K0 + C(1 + log B) fails from 2*10^18 on.
C = 1.4 * 30**6 * 3**4.5 * 36 * (1 + math.log(6)) * 16.2336 * 20.2808 * 25.8511
assert abs(C / 1.22479e17 - 1) < 1e-5
assert 2e18 / 0.249606 > math.log(1.3579) + C * (1 + math.log(2e18)) and C < 2e18 / 0.249606


def mul(u, v):
    w = [0] * 5
    for i in range(3):
        for j in range(3):
            w[i + j] += u[i] * v[j]
    # t^3 = 9t + 2
    w[2] += 9 * w[4]
    w[1] += 2 * w[4] + 9 * w[3]
    w[0] += 2 * w[3]
    return tuple(w[:3])


def inverse(u):
    """The inverse of a unit of norm 1 is the product of the other two conjugates: u^2 - Tr(u) u + e2(u)."""
    tr = 3 * u[0] + 18 * u[2]
    q = mul(u, u)
    tr2 = 3 * q[0] + 18 * q[2]
    e2 = (tr * tr - tr2) // 2
    w = tuple(q[i] - tr * u[i] + (e2 if i == 0 else 0) for i in range(3))
    assert mul(u, w) == (1, 0, 0)
    return w


def power(u, n):
    r = (1, 0, 0)
    for _ in range(abs(n)):
        r = mul(r, u if n > 0 else inverse(u))
    return r


E1, E2 = (1, 9, -3), (1, 4, -2)
assert [(a, b) for a in range(-2, 3) for b in range(-1, 2) if mul(power(E1, a), power(E2, b))[2] == 0] == [(0, 0)]

BOX = [("Matveev", r"2 \cdot 10^{18}"), ("reduction", "12"), ("reduction", "2"), ("search", "(s, t) = (1, 0)")]
ALT = ("Four boxes from left to right, joined by arrows. Matveev's theorem gives the bound 2 times 10^18, a first reduction "
       "gives 12, a second one gives 2, and the search leaves only the solution (s, t) = (1, 0).")


@figure("t8-dsun-pipeline", size=(5.2, 1.1), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.1, 15.3, -1, 1)
    x = 0.0
    wide = [3.4, 2.9, 2.9, 4.0]
    for k, (name, tex) in enumerate(BOX):
        w = wide[k]
        c.polygon([(x, -0.8), (x + w, -0.8), (x + w, 0.8), (x, 0.8)], fill=tint("series1", 0.8) if k == 3 else "white", color="ink",
                  width=0.7)
        c.text((x + w / 2, 0.36), name, size="footnotesize")
        c.label((x + w / 2, -0.32), tex, pos="center", size="footnotesize")
        if k < 3:
            c.arrow((x + w + 0.05, 0), (x + w + 0.62, 0), color="ink", width=0.8)
        x += w + 0.67
