"""T2, Chapter 4, fig:ramk-frobenius. The map z -> z^p on the seventh roots of unity for p = 2, 3, 13 and 29.

The program finds the cycles of k -> pk modulo 7 on 1, ..., 6 and checks that all have the length 3, 6, 2 and 1, the
order of p modulo 7. The arrows are chords, moved apart where a cycle has length 2.
"""

import math

from mhb.figlib import FULL, figure

PRIMES = [2, 3, 13, 29]
ORDER = {}
for p in PRIMES:
    lengths = set()
    for k in range(1, 7):
        j, n = k * p % 7, 1
        while j != k:
            j, n = j * p % 7, n + 1
        lengths.add(n)
    assert len(lengths) == 1
    ORDER[p] = lengths.pop()
assert ORDER == {2: 3, 3: 6, 13: 2, 29: 1}

ALT = ("Four circles with the seven points 1, zeta, ..., zeta^6. For p = 2 the arrows make two triangles, 1, 2, 4 and "
       "3, 6, 5. For p = 3 they make one cycle of length 6. For p = 13 each point is joined to its mirror image. For "
       "p = 29 there are only small loops, since every point is fixed.")


def at(k, r=1.0):
    t = 2 * math.pi * k / 7
    return (r * math.cos(t), r * math.sin(t))


@figure("t2-ramk-frobenius", size=(FULL, 1.95), panels=4, alt=ALT)
def plot(*cs):
    for c, p in zip(cs, PRIMES):
        c.view(-1.5, 1.5, -1.5, 1.5)
        c.circle((0, 0), 1, color="light", width=0.5)
        for k in range(1, 7):
            j = k * p % 7
            a, b = at(k), at(j)
            if j == k:
                c.circle(at(k, 1.15), 0.15, color="accent", width=0.8)
                continue
            d = (b[0] - a[0], b[1] - a[1])
            n = math.hypot(*d)
            u = (d[0] / n, d[1] / n)
            if ORDER[p] == 2:
                if k < j:
                    c.arrow((a[0] + 0.12 * u[0], a[1] + 0.12 * u[1]), (b[0] - 0.12 * u[0], b[1] - 0.12 * u[1]),
                            color="accent", width=0.8, both=True)
                continue
            c.arrow((a[0] + 0.1 * u[0], a[1] + 0.1 * u[1]), (b[0] - 0.12 * u[0], b[1] - 0.12 * u[1]),
                    color="accent", width=0.8)
        for k in range(7):
            c.point(at(k), color="muted" if k == 0 else "ink", r=1.7)
            c.label(at(k, 1.36 if ORDER[p] == 1 and k else 1.12), str(k), pos=360 * k / 7, size="scriptsize", gap=0.8)
        c.caption = rf"$p = {p}$, $f = {ORDER[p]}$"
