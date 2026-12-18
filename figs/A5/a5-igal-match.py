"""A5, Chapter 12, fig:igal-match. The powers of the Frobenius that agree with the family e on three levels.

The family e of ex:igal-not-power has e_4 = 0, e_3 = 1 and e_5 = 1. The power Fr^k agrees with sigma_e on F_(p^n)
exactly when k = e_n mod n. Each row marks the k in 0..80 that agree on one level: k = 0 mod 4, k = 1 mod 3 and
k = 1 mod 5. The columns where all three rows have a dot are the k = 16 mod 60, here 16 and 76, as the Chinese
remainder theorem predicts.
"""

from mhb.figlib import figure, tint


def e(n):
    t = 1
    while n % (2 * t) == 0:
        t *= 2
    m = n // t
    return next(x for x in range(n) if x % t == 0 and x % m == 1 % m)


assert (e(4), e(3), e(5)) == (0, 1, 1)
N = 80
ROWS = [(4, r"k \equiv 0 \pmod 4"), (3, r"k \equiv 1 \pmod 3"), (5, r"k \equiv 1 \pmod 5")]
HITS = {n: [k for k in range(N + 1) if k % n == e(n)] for n, _ in ROWS}
BOTH = [k for k in range(N + 1) if all(k in HITS[n] for n, _ in ROWS)]
assert BOTH == [16, 76]
S = 0.1          # one unit of k on the canvas
Y = {4: 1.5, 3: 1.05, 5: 0.6}

ALT = ("A number line from 0 to 80 with three rows of dots above it. The top row has a dot at each multiple of 4, "
       "the middle row at each k that is 1 more than a multiple of 3, and the bottom row at each k that is 1 more "
       "than a multiple of 5. Two shaded columns, at 16 and at 76, have a dot in all three rows.")


@figure("a5-igal-match", size=(5.3, 1.75), alt=ALT)
def match(c):
    for k in BOTH:
        c.rounded_rect(k * S - 0.12, 0.38, k * S + 0.12, 1.72, 0.06, color=None, fill=tint("accent", 0.8))
        c.label((k * S, 1.72), str(k), pos="above", size="footnotesize", color="accent")
    c.segment((-0.1, 0), (N * S + 0.1, 0), color="ink", width=0.5)
    for k in range(0, N + 1, 4):
        c.tick((k * S, 0), (0, 1), length=4.0 if k % 16 == 0 else 2.5)
        if k % 16 == 0:
            c.label((k * S, 0), str(k), pos="below", size="footnotesize", gap=3)
    for n, text in ROWS:
        c.label((-0.25, Y[n]), text, pos="left", size="footnotesize")
        for k in HITS[n]:
            c.point((k * S, Y[n]), color="accent" if k in BOTH else "ink", r=1.5)
    c.view(-3.0, 8.3, -0.45, 2.05)
