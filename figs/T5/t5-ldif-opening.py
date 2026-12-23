"""T5, Chapter 8, fig:ldif-opening. The prime factors of the discriminants of x^3 - 10 and of its field.

The polynomial discriminant is computed; the field discriminant is it divided by the square of the index 3.
"""

from mhb.figlib import FULL, figure


def factors(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


POLY = -27 * 10 ** 2
FIELD = POLY // 3 ** 2
assert (POLY, FIELD) == (-2700, -300)
COLUMNS = factors(-POLY)
assert COLUMNS == [2, 2, 3, 3, 3, 5, 5] and factors(-FIELD) == [2, 2, 3, 5, 5]
MISSING = (3, 4)

ALT = ("Two rows of squares. The upper row, for -2700, has the primes 2, 2, 3, 3, 3, 5, 5. The lower row, for -300, "
       "has 2, 2, 3, 5, 5. The places of two factors 3 are empty and dashed.")


@figure("t5-ldif-opening", size=(FULL, 1.75), aspect="auto", alt=ALT)
def plot(c):
    c.view(-3.3, 8.6, -0.35, 2.95)
    gap = {2: 0.0, 3: 0.35, 5: 0.7}
    rows = ((1.65, r"-2700", COLUMNS, ()), (0.0, r"-300", COLUMNS, MISSING))
    for y, name, primes, missing in rows:
        c.label((-0.4, y + 0.5), name, pos="left", size="normalsize", gap=0)
        for k, p in enumerate(primes):
            x = 1.02 * k + gap[p]
            box = [(x, y), (x + 0.9, y), (x + 0.9, y + 1.0), (x, y + 1.0)]
            if k in missing:
                c.polygon(box, color="muted", width=0.7, dash="dashed")
                continue
            c.region(box, color="accent" if p == 3 else "muted", edge="accent" if p == 3 else "ink", width=0.9)
            c.label((x + 0.45, y + 0.5), str(p), pos="center", size="normalsize", gap=0)
