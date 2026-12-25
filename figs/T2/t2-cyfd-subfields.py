"""T2, Chapter 9, fig:cyfd-subfields. The subfields of Q(zeta_7) and Q(zeta_15).

The program finds all subgroups H of the unit group modulo n, sorts them by index (the degree of the field) and finds the
pairs with no subgroup between them: these are the lines. It checks that a named number is fixed by exactly the group H
of its field, by a numerical calculation with its conjugates.
"""

import cmath
import itertools
import math

from mhb.figlib import FULL, figure


def groups(n):
    u = [a for a in range(1, n) if math.gcd(a, n) == 1]
    out = set()
    for gens in itertools.product(u, repeat=2):
        h = {1}
        while True:
            new = h | {x * g % n for x in h for g in gens}
            if new == h:
                break
            h = new
        out.add(frozenset(h))
    return u, out


def z(n, k):
    return cmath.exp(2j * math.pi * (k % n) / n)


def fixer(n, f):
    """The a for which the automorphism sigma_a fixes f, given as a function of a."""
    return frozenset(a for a in range(1, n) if math.gcd(a, n) == 1 and abs(f(a) - f(1)) < 1e-9)


def leg(a, q):
    return 1 if pow(a, (q - 1) // 2, q) == 1 else -1


def gauss(n, m, a):
    """sigma_a of the Gauss sum of the prime m, inside Q(zeta_n)."""
    return sum(leg(t, m) * z(n, a * t * (n // m)) for t in range(1, m))


F7 = {r"\mathbb{Q}(\zeta_7)": ((0, 3), lambda a: z(7, a)), r"\mathbb{Q}(\theta_7)": ((-0.75, 2), lambda a: z(7, a) + z(7, -a)),
      r"\mathbb{Q}(\sqrt{-7})": ((0.75, 1), lambda a: gauss(7, 7, a)), r"\mathbb{Q}": ((0, 0), lambda a: 1)}
F15 = {r"\mathbb{Q}(\zeta_{15})": ((1.35, 3), lambda a: z(15, a)), r"\mathbb{Q}(\zeta_5)": ((0, 2), lambda a: z(15, 3 * a)),
       r"\mathbb{Q}(\theta_{15})": ((1.35, 2), lambda a: z(15, a) + z(15, -a)),
       r"\mathbb{Q}(\sqrt{-3}, \sqrt5)": ((2.95, 2), lambda a: gauss(15, 3, a) + 2 * gauss(15, 5, a)),
       r"\mathbb{Q}(\sqrt5)": ((1.35, 1), lambda a: gauss(15, 5, a)),
       r"\mathbb{Q}(\sqrt{-3})": ((2.75, 1), lambda a: gauss(15, 3, a)),
       r"\mathbb{Q}(\sqrt{-15})": ((4.15, 1), lambda a: gauss(15, 3, a) * gauss(15, 5, a)),
       r"\mathbb{Q}": ((1.35, 0), lambda a: 1)}
assert abs(gauss(15, 3, 1) ** 2 + 3) < 1e-9 and abs(gauss(15, 5, 1) ** 2 - 5) < 1e-9 and abs(gauss(7, 7, 1) ** 2 + 7) < 1e-9


def lattice(n, fields):
    u, hs = groups(n)
    of = {name: fixer(n, f) for name, (_, f) in fields.items()}
    assert set(of.values()) == hs and len(of) == len(hs)
    lines = [(a, b) for a in of for b in of if of[a] < of[b] and not any(of[a] < h < of[b] for h in hs)]
    return {name: len(u) // len(h) for name, h in of.items()}, lines


D7, L7 = lattice(7, F7)
D15, L15 = lattice(15, F15)
assert sorted(D7.values()) == [1, 2, 3, 6] and sorted(D15.values()) == [1, 2, 2, 2, 4, 4, 4, 8]
assert len(L7) == 4 and len(L15) == 11
assert fixer(15, F15[r"\mathbb{Q}(\sqrt{-15})"][1]) == {1, 2, 4, 8} and fixer(15, F15[r"\mathbb{Q}(\sqrt5)"][1]) == {1, 4, 11, 14}

ALT = ("Two diagrams of fields with Q at the bottom. Left, Q(zeta_7) with the two fields between, Q(theta_7) of degree 3 "
       "and Q(sqrt(-7)) of degree 2. Right, Q(zeta_15) above Q(zeta_5), Q(theta_15) and Q(sqrt(-3), sqrt 5) of degree 4, "
       "and below them Q(sqrt 5), Q(sqrt(-3)) and Q(sqrt(-15)) of degree 2. Q(sqrt 5) is in all three fields of degree 4.")


@figure("t2-cyfd-subfields", size=(FULL, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.0, 8.6, -0.3, 3.3)
    for x0, fields, lines, side in ((0, F7, L7, -1.65), (3.2, F15, L15, 8.3)):
        for a, b in lines:
            (x, y), (s, t) = fields[a][0], fields[b][0]
            k = 0.2
            c.segment((x0 + x + k * (s - x) / (y - t), y - k), (x0 + s + k * (x - s) / (y - t), t + k), color="muted", width=0.7)
        for name, ((x, y), _) in fields.items():
            c.label((x0 + x, y), name, pos="center", size="footnotesize")
        rows = sorted({(y, d) for (name, ((_, y), _)), d in zip(fields.items(), (D7 if fields is F7 else D15).values())})
        for y, d in rows:
            c.label((side, y), str(d), pos="center", color="accent", size="footnotesize")
    c.segment((2.0, -0.2), (2.0, 3.2), color="light", width=0.6)
