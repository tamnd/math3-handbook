"""T5, Chapter 11, fig:lqfm-classes. The classes of quadratic forms over Q_5 of rank 1 to 4, by d and epsilon.

The program takes all diagonal forms with entries 1, 2, 5, 10, computes d and the Hasse invariant, and looks for a
primitive zero modulo 5^3. The form in a box is the first one with these invariants, an anisotropic one if there is one.
"""

import itertools

from mhb.figlib import FULL, figure, tint

CL, P, M = [1, 2, 5, 10], 5, 125
SQ = {x * x % M for x in range(M)}
UNIT_SQ = {x * x % M for x in range(M) if x % P}


def split(a):
    return (1, a // 5) if a % 5 == 0 else (0, a)


def leg(u):
    return 1 if u % 5 in (1, 4) else -1


def symbol(a, b):   # q = 5, so the sign (-1)^((q - 1)/2) is 1
    (s, u), (t, w) = split(a), split(b)
    return leg(u) ** t * leg(w) ** s


def cls(n):
    k = 0
    while n % 5 == 0:
        n, k = n // 5, k + 1
    return (5 if k % 2 else 1) * (1 if leg(n) == 1 else 2)


def invariants(f):
    d, e = 1, 1
    for i, a in enumerate(f):
        d = cls(d * a)
        for b in f[i + 1:]:
            e *= symbol(a, b)
    return d, e


def isotropic(f):
    """A primitive zero modulo 125; sums of all entries, with a mark that some coordinate is a unit."""
    level = {(0, False)}
    for a in f:
        level = {((s + a * t) % M, on or t in UNIT_SQ) for s, on in level for t in SQ}
    return (0, True) in level


FORMS = {}
for n in range(1, 5):
    for f in itertools.combinations_with_replacement(CL, n):
        key = (n, *invariants(f))
        zero = isotropic(f)
        old = FORMS.setdefault(key, (f, zero))
        assert old[1] == zero   # the invariants decide if there is a zero
assert [sum(k[0] == n for k in FORMS) for n in range(1, 5)] == [4, 7, 8, 8]
assert [sum(k[0] == n and not z for k, (_, z) in FORMS.items()) for n in range(1, 5)] == [4, 6, 4, 1]
assert FORMS[4, 1, -1][0] == (1, 2, 5, 10) and (2, 1, -1) not in FORMS

ALT = ("A table with the ranks 1 to 4 as columns, each one split into the Hasse invariant 1 and -1, and the classes "
       "1, 2, 5, 10 of the discriminant as rows. Each box has a diagonal form. Crossed boxes: rank 1 with -1, and "
       "rank 2 with d = 1 and -1. Filled boxes: all of rank 1, rank 2 with d = 2, 5, 10, rank 3 with -1, and rank 4 "
       "with d = 1 and -1, which is the form with the entries 1, 2, 5, 10.")


@figure("t5-lqfm-classes", size=(FULL, 1.9), aspect="auto", alt=ALT)
def plot(c):
    widths = {1: 1.35, 2: 2.0, 3: 2.75, 4: 3.25}
    c.view(-1.5, 19.6, -4.15, 2.0)
    c.label((-0.75, 0.45), "d", pos="center", size="footnotesize", color="muted", gap=0)
    for i, d in enumerate(CL):
        c.label((-0.75, -i - 0.5), str(d), pos="center", size="footnotesize", gap=0)
    x = 0.0
    for n, w in widths.items():
        c.text((x + w, 1.55), f"rank ${n}$", size="footnotesize", gap=0)
        for e in (1, -1):
            c.label((x + w / 2, 0.45), rf"\varepsilon = {e}", pos="center", size="scriptsize", color="muted", gap=0)
            for i, d in enumerate(CL):
                x0, x1, y0, y1 = x + 0.06, x + w - 0.06, -i - 0.93, -i - 0.07
                box = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
                if (n, d, e) not in FORMS:
                    c.segment((x0, y0), (x1, y1), color="muted", width=0.5)
                    c.segment((x0, y1), (x1, y0), color="muted", width=0.5)
                    c.polygon(box, color="muted", width=0.5)
                    continue
                f, zero = FORMS[n, d, e]
                c.polygon(box, color="muted" if zero else "accent", width=0.5 if zero else 0.9,
                          fill=None if zero else tint("accent", 0.7))
                c.label(((x0 + x1) / 2, (y0 + y1) / 2), ",".join(map(str, f)), pos="center", size="scriptsize",
                        gap=0)
            x += w
        x += 0.25
