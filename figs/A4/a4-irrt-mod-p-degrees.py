"""A4, Chapter 6, fig:irrt-mod-p-degrees. The factor degrees of x^5 - x - 1 modulo the primes below 50.

Each row is one prime, and each bar one irreducible factor modulo that prime, as long as its degree. The program
factors x^5 - x - 1 over F_p by trial division for each prime p < 50, checks that the degrees add up to 5, and checks
that exactly four patterns occur: 5; 2, 3; 1, 4; and 1, 1, 3.
"""

from mhb.figlib import FULL, figure, tint

F = [-1, -1, 0, 0, 0, 1]            # x^5 - x - 1, from the constant term up
PRIMES = [p for p in range(2, 50) if all(p % q for q in range(2, p))]


def divmod_p(f, g, p):
    """Quotient and remainder of f by the monic g over F_p."""
    f = [a % p for a in f]
    q = [0] * max(len(f) - len(g) + 1, 1)
    while len(f) >= len(g) and any(f):
        c, s = f[-1], len(f) - len(g)
        q[s] = c
        for i, b in enumerate(g):
            f[s + i] = (f[s + i] - c * b) % p
        f = f[:-1]
        while len(f) > 1 and f[-1] == 0:
            f = f[:-1]
    return q, f


def monics(p, d):
    for k in range(p ** d):
        f = []
        for _ in range(d):
            f.append(k % p)
            k //= p
        yield f + [1]


def degrees(f, p):
    """The degrees of the irreducible factors of the monic f over F_p, by trial division, in increasing order."""
    out, d = [], 1
    f = [a % p for a in f]
    while 2 * d <= len(f) - 1:
        for g in monics(p, d):
            while True:
                q, r = divmod_p(f, g, p)
                if any(r):
                    break
                out.append(d)
                f = q
        d += 1
    if len(f) > 1:
        out.append(len(f) - 1)
    return out


DEG = {p: degrees(F, p) for p in PRIMES}
assert all(sum(v) == 5 for v in DEG.values())
assert DEG[2] == [2, 3] and DEG[23] == [1, 4] and DEG[5] == [5]
assert {tuple(v) for v in DEG.values()} == {(5,), (2, 3), (1, 4), (1, 1, 3)}

ALT = ("A chart with one row for each prime below 50, from 2 at the top to 47 at the bottom, split into two columns. "
       "Each row shows the factors of x^5 - x - 1 modulo that prime as bars whose lengths are their degrees. "
       + "; ".join(f"p = {p}: " + ", ".join(map(str, DEG[p])) for p in PRIMES) + ".")

SHADE = {(5,): "series3", (2, 3): "series1", (1, 4): "series2", (1, 1, 3): "muted"}


def rows(c, primes):
    for i, p in enumerate(primes):
        y = -i * 0.5
        c.label((-0.3, y), str(p), pos="left", size="scriptsize")
        x = 0.0
        col = SHADE[tuple(DEG[p])]
        for d in DEG[p]:
            c.rounded_rect(x + 0.04, y - 0.17, x + d - 0.04, y + 0.17, 0.06, color=col, width=0.5,
                           fill=tint(col, 0.6))
            c.label((x + d / 2, y), str(d), pos="center", size="tiny")
            x += d


@figure("a4-irrt-mod-p-degrees", size=(FULL, 2.4), panels=2, alt=ALT)
def mod_p_degrees(a, b):
    rows(a, PRIMES[:8])
    rows(b, PRIMES[8:])
