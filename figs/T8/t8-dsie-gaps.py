"""T8, Chapter 7, fig:dsie-gaps. The denominators 2 <= q <= 10^12 of the fractions p/q with |alpha - p/q| < q^-2.2,
for the cube roots of 2, 3 and 5, on a line with the scale log log q.

The program finds the fractions with q <= 2000 by a search over all p, and the larger ones among the convergents: for
q > 32 the inequality gives |alpha - p/q| < 1/(2q^2), so p/q is a convergent (Legendre). It works with integers and
cube roots of integers. It checks the gap principle: no fraction lies on the bar from q to q^1.2 / 2 of another one.
"""

from math import gcd, log, log10

from mhb.figlib import figure

TAU, QMAX = 2.2, 10**12
assert 2 * 32**2 <= 32**TAU


def icbrt(n):
    """The floor of the cube root of the integer n >= 1, by Newton's method in integers."""
    x = 1 << ((n.bit_length() + 2) // 3 + 1)
    while True:
        y = (2 * x + n // (x * x)) // 3
        if y >= x:
            break
        x = y
    while x**3 > n:
        x -= 1
    while (x + 1) ** 3 <= n:
        x += 1
    return x


def good(N, p, q):
    """|N^(1/3) - p/q| < q^-TAU, decided with 60 digits."""
    scale = 10**60
    a = icbrt(N * scale**3 * q**3)  # floor of N^(1/3) q 10^60
    return abs(a - p * scale) / scale < q ** (1 - TAU)


def convergents(N):
    """The convergents of N^(1/3) with q <= QMAX, from the floor of N^(1/3) x 10^40."""
    scale = 10**40
    num, den = icbrt(N * scale**3), scale
    h0, h1, k0, k1 = 0, 1, 1, 0
    while True:
        a = num // den
        h0, h1, k0, k1 = h1, a * h1 + h0, k1, a * k1 + k0
        if k1 > QMAX:
            return
        yield h1, k1
        num, den = den, num - a * den


ROWS = {}
for N in (2, 3, 5):
    found = set()
    for q in range(2, 2001):
        c = icbrt(N * q**3)
        for p in range(c - 1, c + 3):
            if gcd(p, q) == 1 and good(N, p, q):
                found.add((p, q))
    for p, q in convergents(N):
        if q > 2000 and good(N, p, q):
            found.add((p, q))
    ROWS[N] = sorted(q for _, q in found)
    qs = ROWS[N]
    assert len(set(qs)) == len(qs)
    for q in qs:
        assert not any(q < r <= q ** (TAU - 1) / 2 for r in qs)
assert ROWS[2][:5] == [3, 4, 23, 27, 50] and 504 in ROWS[2] and 76504 in ROWS[2]


def xpos(q):
    return log10(log(q))


ALT = ("Three horizontal lines for the cube roots of 2, 3 and 5, with a scale of log log q from q = 2 to 10^12. On "
       "each line the denominators of the good fractions are points. From each point with q above 32 a short bar goes "
       "to the right, and the next point always lies beyond it. The first bars are hidden under their points.")


@figure("t8-dsie-gaps", size=(4.8, 2.1), aspect="auto", alt=ALT)
def plot(c):
    x0, x1 = xpos(2), xpos(QMAX)
    c.view(x0 - 0.42, x1 + 0.12, -0.9, 3.0)
    for row, N in enumerate((2, 3, 5)):
        y = 2.2 - row
        c.path([(x0, y), (x1, y)], color="light", width=0.5)
        c.label((x0, y), rf"\sqrt[3]{{{N}}}", pos="left", size="footnotesize", gap=8)
        for q in ROWS[N]:
            end = q ** (TAU - 1) / 2
            if end > q:
                c.path([(xpos(q), y), (xpos(min(end, QMAX)), y)], color="accent", width=2.2)
        for q in ROWS[N]:
            c.point((xpos(q), y), color="ink", r=1.6)
    for q, lab in ((10, "10"), (10**3, "10^3"), (10**6, "10^6"), (10**12, "10^{12}")):
        c.tick((xpos(q), -0.35), (0, 1))
        c.label((xpos(q), -0.35), lab, pos="below", size="footnotesize")
    c.path([(x0, -0.35), (x1, -0.35)], color="ink", width=0.5)
    c.label((x0, -0.35), "q", pos="left", size="footnotesize", gap=8)
