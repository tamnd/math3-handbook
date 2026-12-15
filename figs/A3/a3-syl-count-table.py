"""A3, Chapter 5, fig:syl-count-table. What the Sylow counts say about the orders up to 60.

Each order n from 1 to 60 is a cell. The program sorts the orders: 1; the primes; the other prime powers, where the
center is not trivial; the orders where the third theorem forces n_p = 1 for some prime p, so a Sylow subgroup is
normal; and the orders that the third theorem leaves open, which are 12, 24, 30, 36, 48, 56 and 60. The section rules
out all of them but 60 by further counting, and A5 has order 60.
"""

from mhb.figlib import FULL, figure, tint


def primes(n):
    ps, d = [], 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ps.append(n)
    return ps


def admissible(n, p):
    m = n
    while m % p == 0:
        m //= p
    return [d for d in range(1, m + 1) if m % d == 0 and d % p == 1]


def kind(n):
    if n == 1:
        return "one"
    ps = primes(n)
    if len(ps) == 1:
        return "prime" if ps[0] == n else "power"
    return "forced" if any(admissible(n, p) == [1] for p in ps) else "open"


KINDS = {n: kind(n) for n in range(1, 61)}
assert [n for n in KINDS if KINDS[n] == "open"] == [12, 24, 30, 36, 48, 56, 60]
STYLE = {"one": ("white", "muted"), "prime": (tint("series1", 0.6), "series1"),
         "power": (tint("series2", 0.7), "series2"), "forced": (tint("series3", 0.8), "series3"),
         "open": ("series4", "series4")}
KEY = [("prime", "prime"), ("power", "prime power"), ("forced", r"some $n_p = 1$ is forced"),
       ("open", "left open")]

ALT = ("A grid of 60 cells in six rows of ten, holding the numbers 1 to 60. The primes are shaded in one colour, the "
       "other prime powers in a second, the orders where some n_p must be 1 in a third, and the seven orders 12, 24, "
       "30, 36, 48, 56 and 60, which the count leaves open, in a dark fourth colour. A key below names the colours.")


@figure("a3-syl-count-table", size=(FULL, 2.6), alt=ALT)
def table(c):
    s = 0.62
    for n in range(1, 61):
        r, col = divmod(n - 1, 10)
        x, y = col * s, -r * s
        fill, edge = STYLE[KINDS[n]]
        c.rounded_rect(x, y, x + s * 0.92, y + s * 0.92, 0.05, color=edge, width=0.6, fill=fill)
        c.label((x + s * 0.46, y + s * 0.46), str(n), pos="center", size="footnotesize",
                color="white" if KINDS[n] == "open" else "ink")
    for (k, words), x in zip(KEY, [0.0, 1.3, 3.0, 5.0]):
        fill, edge = STYLE[k]
        c.rounded_rect(x, -6 * s + 0.05, x + 0.25, -6 * s + 0.3, 0.03, color=edge, width=0.6, fill=fill)
        c.text((x + 0.32, -6 * s + 0.175), words, pos="right", size="scriptsize")
