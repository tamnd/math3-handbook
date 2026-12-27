"""A15, Chapter 4, fig:tnsf-sieve. The tests of the sieve for the orders of simple groups, for the numbers from 1 to 1000."""

from math import factorial, gcd

from mhb.figlib import FULL, figure, tint


def factors(n):
    out, p = {}, 2
    while n > 1:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    return out


def sieve(n):
    f = factors(n)
    if len(f) <= 1:
        return "power"
    cand = {p: [d for d in range(1, n // p**e + 1) if n // p**e % d == 0 and d % p == 1] for p, e in f.items()}
    if any(c == [1] for c in cand.values()):
        return "sylow"
    cand = {p: [d for d in c if d > 1 and (d > 12 or factorial(d) // 2 % n == 0)] for p, c in cand.items()}
    if any(not c for c in cand.values()):
        return "index"
    for p, e in f.items():
        a = {1: p - 1, 2: (p - 1) * (p * p - 1)}.get(e)
        if a and all(gcd(n // (d * p**e), a) == 1 for d in cand[p]):
            return "transfer"
    return "two" if len(f) == 2 else "left"


RESULT = {n: sieve(n) for n in range(1, 1001)}
COUNT = {k: sum(v == k for v in RESULT.values()) for k in ("power", "sylow", "index", "transfer", "two", "left")}
assert COUNT == {"power": 194, "sylow": 714, "index": 33, "transfer": 33, "two": 5, "left": 21}
assert all(factorial(d) // 2 % n == 0 for n in (60, 720, 840, 960) for d in (13, 14))
LEFT = [n for n in RESULT if RESULT[n] == "left"]
assert LEFT == [60, 120, 168, 180, 264, 336, 360, 420, 480, 504, 528, 560, 612, 660, 672, 720, 756, 760, 792, 840, 960]
ALT = ("A table of small cells with 20 rows and 50 columns for the numbers 1 to 1000. The rows end with 50, 100 and so on up to 1000. "
       "Most cells are light, for the Sylow test. Nearly 200 cells are empty, more of them in the upper rows. Small circles, dots and crosses mark "
       "71 cells, and 21 cells are filled with a strong color. Many of these marks stand in the columns with the numbers 10, 12, 20, 24, 30 and 40.")
W = 0.22


def mark(c, kind, x, y):
    if kind == "sylow":
        c.path([(x - W / 2, y - W / 2), (x + W / 2, y - W / 2), (x + W / 2, y + W / 2), (x - W / 2, y + W / 2)], closed=True,
               color="muted", width=0.2, fill=tint("accent", 0.8))
    elif kind == "left":
        c.path([(x - W / 2, y - W / 2), (x + W / 2, y - W / 2), (x + W / 2, y + W / 2), (x - W / 2, y + W / 2)], closed=True,
               color="accent", width=0.2, fill="accent")
    elif kind == "index":
        c.point((x, y), r=1.7, hollow=True)
    elif kind == "transfer":
        c.point((x, y), r=1.7)
    elif kind == "two":
        for s in (-1, 1):
            c.segment((x - 0.07, y - s * 0.07), (x + 0.07, y + s * 0.07), width=1.1)


@figure("a15-tnsf-sieve", size=(FULL, 2.9), alt=ALT)
def draw(c):
    for r in range(20):       # the light cells of a row, joined to strips
        k = 0
        while k < 50:
            m = k
            while m < 50 and RESULT[50 * r + m + 1] == "sylow":
                m += 1
            if m > k:
                x0, x1, y = (k - 0.5) * W, (m - 0.5) * W, -r * W
                c.path([(x0, y - W / 2), (x1, y - W / 2), (x1, y + W / 2), (x0, y + W / 2)], closed=True, color=tint("accent", 0.8),
                       width=0.1, fill=tint("accent", 0.8))
            k = max(m, k + 1)
        c.label((50 * W - 0.05, -r * W), str(50 * r + 50), pos="right", size="scriptsize")
    for i in range(51):
        c.segment(((i - 0.5) * W, 0.5 * W), ((i - 0.5) * W, -19.5 * W), color="muted", width=0.2)
    for i in range(21):
        c.segment((-0.5 * W, (0.5 - i) * W), (49.5 * W, (0.5 - i) * W), color="muted", width=0.2)
    for n, kind in RESULT.items():
        if kind not in ("sylow", "power"):
            mark(c, kind, (n - 1) % 50 * W, -((n - 1) // 50) * W)
    for k in (1, 10, 20, 30, 40, 50):
        c.label(((k - 1) * W, 0.24), str(k), pos="center", size="scriptsize")
    for x, kind, word in ((0.0, "power", "prime power"), (2.45, "sylow", "Sylow"), (4.0, "index", "index"), (5.4, "transfer", "transfer"),
                          (7.15, "two", "two primes"), (9.35, "left", "left")):
        y = -21.0 * W
        c.path([(x - W / 2, y - W / 2), (x + W / 2, y - W / 2), (x + W / 2, y + W / 2), (x - W / 2, y + W / 2)], closed=True,
               color="muted", width=0.4)
        mark(c, kind, x, y)
        c.text((x + 0.13, y), word, pos="right", size="scriptsize")
