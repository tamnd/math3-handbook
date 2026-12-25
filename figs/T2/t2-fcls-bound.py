"""T2, Chapter 6, fig:fcls-bound. The primes of norm at most the Minkowski bound in the seven fields of Section 6.3.

For each field the program factors the minimal polynomial of a generator of the ring of integers modulo p. The degrees
of the factors give the norms (Kummer and Dedekind). It checks the bounds and the lists of the text.
"""

import itertools
import math

from mhb.figlib import WIDE, figure


def trim(f):
    while f and f[-1] == 0:
        f = f[:-1]
    return f


def divide(f, g, p):                                  # polynomials with the constant term first, g monic
    f, q = list(f), [0] * max(len(f) - len(g) + 1, 0)
    for k in range(len(f) - len(g), -1, -1):
        q[k] = f[k + len(g) - 1] % p
        for i, x in enumerate(g):
            f[k + i] = (f[k + i] - q[k] * x) % p
    return q, trim(f)


def degrees(f, p):
    """The degrees of the different irreducible factors of the monic f modulo p."""
    f, out, n = [x % p for x in f], [], 1
    while len(f) > 1:
        found = False
        for low in itertools.product(range(p), repeat=n):
            g = [*low, 1]
            q, r = divide(f, g, p)
            if not r:
                out.append(n)
                while not r:
                    f = q
                    q, r = divide(f, g, p) if len(f) >= len(g) else ([], [1])
                found = True
                break
        if not found:
            n += 1
    return out


def bound(n, r2, d):
    return (4 / math.pi) ** r2 * math.factorial(n) / n ** n * math.sqrt(abs(d))


FIELDS = [(r"\mathbb{Q}(\sqrt{-5})", [5, 0, 1], 1, -20), (r"\mathbb{Q}(\sqrt{-23})", [6, -1, 1], 1, -23),
          (r"\mathbb{Q}(\sqrt{10})", [-10, 0, 1], 0, 40), (r"\mathbb{Q}(\sqrt{-14})", [14, 0, 1], 1, -56),
          (r"\mathbb{Q}(\sqrt{-30})", [30, 0, 1], 1, -120), (r"\mathbb{Q}(\sqrt[3\mkern2mu]{7})", [-7, 0, 0, 1], 1, -1323),
          (r"\mathbb{Q}(\zeta_7)", [1] * 7, 3, -7 ** 5)]
ROWS = []
for name, f, r2, d in FIELDS:
    M = bound(len(f) - 1, r2, d)
    norms = sorted(p ** k for p in (2, 3, 5, 7) if p <= M for k in degrees(f, p) if p ** k <= M)
    ROWS.append((name, M, norms))
assert [r[2] for r in ROWS] == [[2], [2, 2, 3, 3], [2, 3, 3], [2, 3, 3], [2, 3, 5], [2, 3, 4, 5, 7], []]
assert [int(1000 * r[1]) for r in ROWS] == [2847, 3053, 3162, 4764, 6973, 10291, 4129]

ALT = ("Seven rows over one scale from 1 to 11, one for each field, with a vertical mark at the bound. Q(sqrt -5): a "
       "dot at 2, mark at 2.8. Q(sqrt -23): two dots at 2 and two at 3, mark at 3.1. Q(sqrt 10) and Q(sqrt -14): one "
       "at 2, two at 3, marks at 3.2 and 4.8. Q(sqrt -30): dots at 2, 3, 5, mark at 7.0. Q(cube root of 7): dots at "
       "2, 3, 4, 5, 7, mark at 10.3. Q(zeta 7): no dot, mark at 4.1.")


@figure("t2-fcls-bound", size=(WIDE, 2.9), alt=ALT, aspect="auto")
def plot(c):
    for i, (name, M, norms) in enumerate(ROWS):
        y = -i
        c.segment((1, y), (M, y), color="muted", width=0.5)
        c.segment((M, y - 0.27), (M, y + 0.27), color="accent", width=1.2)
        c.label((0.8, y), name, pos="left", size="footnotesize")
        for q in set(norms):
            n = norms.count(q)
            for k in range(n):
                c.point((q, y + (0 if n == 1 else 0.17 - 0.34 * k)), color="ink", r=1.9)
    y = -len(ROWS) + 0.25
    c.segment((1, y), (11, y), color="ink", width=0.5)
    for x in range(1, 12):
        c.tick((x, y), (0, 1))
        c.label((x, y), str(x), pos="below", size="footnotesize")
    c.text((11.1, y), "norm", pos="right", size="footnotesize")
