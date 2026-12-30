"""D6, Chapter 1, fig:ptab-lattice. Young's lattice up to the size 5, with the interval from (2) to (3, 2).

The program lists the partitions of 0 to 5 and the pairs that differ by one cell. It checks that the partition lambda
has f^lambda chains from below, with the sum of the squares n!, and that the interval has six elements and three
saturated chains.
"""

from math import factorial

from mhb.figlib import FULL, figure, style, tint


def parts(n, m=None):
    m = n if m is None else m
    if n == 0:
        return [()]
    return [(a,) + r for a in range(min(n, m), 0, -1) for r in parts(n - a, a)]


def inside(mu, lam):
    return len(mu) <= len(lam) and all(a <= b for a, b in zip(mu, lam))


RANK = [parts(n) for n in range(6)]
EDGES = [(m, k) for n in range(5) for m in RANK[n] for k in RANK[n + 1] if inside(m, k)]
F = {(): 1}
for n in range(1, 6):
    for k in RANK[n]:
        F[k] = sum(F[m] for m, u in EDGES if u == k)
    assert sum(F[k] ** 2 for k in RANK[n]) == factorial(n)
LOW, HIGH = (2,), (3, 2)
INTERVAL = {k for r in RANK for k in r if inside(LOW, k) and inside(k, HIGH)}


def chains(a, b):
    return 1 if a == b else sum(chains(u, b) for m, u in EDGES if m == a and inside(u, b))


assert len(INTERVAL) == 6 and chains(LOW, HIGH) == 3

B = 0.088                                       # the side of a cell
Y = [0.0, 0.42, 0.92, 1.52, 2.22, 2.98]         # the height of each size
GAPX = [0, 0, 1.0, 1.0, 0.92, 0.79]             # the distance of neighbors in a row
AT = {k: ((i - (len(r) - 1) / 2) * GAPX[n], Y[n]) for n, r in enumerate(RANK) for i, k in enumerate(r)}
M = 0.045


def box(k):
    (x, y), w, h = AT[k], max(k[0] if k else 1, 1) * B / 2 + M, max(len(k), 1) * B / 2 + M
    return x, y, w, h


def leave(k, to):
    x, y, w, h = box(k)
    dx, dy = to[0] - x, to[1] - y
    t = min(w / abs(dx) if dx else 9e9, h / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


ALT = ("The partitions of 0 to 5 in six rows, the empty one at the bottom, drawn as small diagrams. The rows hold 1, 1, "
       "2, 3, 5 and 7 diagrams. A line joins two diagrams that differ by one cell. Six diagrams are colored: 2, then 3 "
       "and 2 1, then 3 1 and 2 2, then 3 2. The colored lines form three ways from 2 up to 3 2: through 3 and 3 1, "
       "through 2 1 and 3 1, and through 2 1 and 2 2.")


@figure("d6-ptab-lattice", size=(FULL * 0.95, 3.5), alt=ALT)
def lattice(c):
    for m, k in EDGES:
        on = m in INTERVAL and k in INTERVAL
        c.segment(leave(m, AT[k]), leave(k, AT[m]), color="accent" if on else "muted",
                  width=style.CURVE if on else style.CONSTR)
    for k, (x, y) in AT.items():
        if not k:
            c.label((x, y), r"\emptyset", pos="center", size="small")
            continue
        x0, y0 = x - k[0] * B / 2, y + len(k) * B / 2
        for i, r in enumerate(k):
            for j in range(r):
                p, q = x0 + j * B, y0 - i * B
                c.polygon([(p, q), (p + B, q), (p + B, q - B), (p, q - B)], width=0.4,
                          fill=tint("accent", 0.55) if k in INTERVAL else "white", color="ink")
    for n in range(6):
        c.label((-2.84, Y[n]), str(n), pos="center", size="footnotesize", color="muted")
