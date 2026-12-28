"""G14, Chapter 10, fig:adrc-diamond. Hodge diamonds of P^2, of a quartic surface, and of P^1 x C."""

from mhb.figlib import FULL, figure

GENUS = 100                           # stands for the letter g: all numbers below are a + bg with small a and b


def show(v):
    a, b = v % GENUS, v // GENUS
    return str(a) if b == 0 else ("" if b == 1 else str(b)) + "g" + (f"+{a}" if a else "")


def binomial(a, k):
    """a(a-1)...(a-k+1)/k!, also for negative a."""
    b = 1
    for i in range(k):
        b = b * (a - i) // (i + 1)
    return b


def kunneth(a, b):
    """Hodge numbers of a product of two curves."""
    h = [[0] * 3 for _ in range(3)]
    for p in range(2):
        for q in range(2):
            for s in range(2):
                for t in range(2):
                    h[p + s][q + t] += a[p][q] * b[s][t]
    return h


def surface(s):
    """Hodge numbers of a smooth surface of degree s in P^3."""
    def chi(m):
        return binomial(m + 3, 3) - binomial(m - s + 3, 3)

    pg = binomial(s - 1, 3)
    h11 = chi(0) + chi(-s) - 4 * chi(-1)
    assert 3 * h11 == s * (2 * s * s - 6 * s + 7) and chi(0) == 1 + pg
    return [[1, 0, pg], [0, h11, 0], [pg, 0, 1]]


DIAMONDS = [(r"\mathbb{P}^2", [[1, 0, 0], [0, 1, 0], [0, 0, 1]]),
            (r"\text{degree } 4 \text{ in } \mathbb{P}^3", surface(4)),
            (r"\mathbb{P}^1 \times C", kunneth([[1, 0], [0, 1]], [[1, GENUS], [GENUS, 1]]))]
SUMS = [[sum(h[p][n - p] for p in range(3) if 0 <= n - p <= 2) for n in range(5)] for _, h in DIAMONDS]
assert SUMS == [[1, 0, 1, 0, 1], [1, 0, 22, 0, 1], [1, 2 * GENUS, 2, 2 * GENUS, 1]]
assert all(h[p][q] == h[2 - p][2 - q] for _, h in DIAMONDS for p in range(3) for q in range(3))

ALT = ("Three diamonds of numbers with h^{0,0} at the bottom. Projective plane: 1; 0 0; 0 1 0; 0 0; 1. Quartic surface: 1; "
       "0 0; 1 20 1; 0 0; 1. Product of the projective line with a curve of genus g: 1; g g; 0 2 0; g g; 1. The sums of the rows "
       "stand at the right of each diamond: 1, 0, 1, 0, 1 and 1, 0, 22, 0, 1 and 1, 2g, 2, 2g, 1.")


@figure("g14-adrc-diamond", size=(FULL, 2.1), alt=ALT)
def diamond(c):
    for k, (name, h) in enumerate(DIAMONDS):
        x = 5.6 * k
        c.region([(x, -0.75), (x + 1.75, 2), (x, 4.75), (x - 1.75, 2)], color="muted", k=0.92)
        c.label((x, 5.0), name, pos="above", size="small")
        for p in range(3):
            for q in range(3):
                c.label((x + 0.85 * (p - q) / 1.35, p + q), show(h[p][q]), pos="center", size="small")
        for n, v in enumerate(SUMS[k]):
            c.label((x + 2.55, n), show(v), pos="center", size="small", color="series1")
