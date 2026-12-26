"""P5, Chapter 6, fig:lziv-rate. Bits for each letter of three codes on texts of 10^3 to 10^6 letters.

The texts come from the generator of examples/P5/universal with the seed 1. The program parses each text, adds the
costs of the estimator, and checks the numbers of the tests of the package.
"""

import math

from mhb.figlib import FULL, figure


def uniform(seed):
    """The generator SplitMix64 of examples/P5/universal, as numbers in [0, 1)."""
    word, state = (1 << 64) - 1, seed
    while True:
        state = (state + 0x9E3779B97F4A7C15) & word
        z = (state ^ state >> 30) * 0xBF58476D1CE4E5B9 & word
        z = (z ^ z >> 27) * 0x94D049BB133111EB & word
        yield ((z ^ z >> 31) >> 11) / 2**53


def coin(seed, n, p):
    g = uniform(seed)
    return [int(next(g) < p) for _ in range(n)]


def chain(seed, n):
    """The stationary chain of Section 4.7, with the rows (0.9, 0.1) and (0.4, 0.6)."""
    g, chance, x = uniform(seed), 0.2, []
    for _ in range(n):
        x.append(int(next(g) < chance))
        chance = (0.1, 0.6)[x[-1]]
    return x


def phrases(x):
    """The length of the code word of Lempel and Ziv for two letters, divided by the number of letters."""
    tree, at, bits = {}, 0, 0
    for a in x:
        node = 2 * at + a
        if node in tree:
            at = tree[node]
            continue
        bits += len(tree).bit_length() + 1              # the pointer of phrase j has the bits of j - 1
        tree[node] = len(tree) + 1
        at = 0
    if at:
        bits += len(tree).bit_length()
    return bits / len(x)


def estimator(x, k):
    """The cost of the estimator with one pair of counts for each block of k letters, divided by the length."""
    counts, past, total = {}, (), 0.0
    for a in x:
        c = counts.setdefault(past, [0, 0])
        total -= math.log2((c[a] + 0.5) / (c[0] + c[1] + 1))
        c[a] += 1
        past = (*past, a)[-k:] if k else ()
    return total / len(x)


def h(t):
    return -t * math.log2(t) - (1 - t) * math.log2(1 - t)


SIZES = (3, 4, 5, 6)
COIN, STATES = coin(1, 10**6, 0.1), chain(1, 10**6)
COIN_LZ = [phrases(COIN[:10**e]) for e in SIZES]
COIN_0 = [estimator(COIN[:10**e], 0) for e in SIZES]
CHAIN_LZ = [phrases(STATES[:10**e]) for e in SIZES]
CHAIN_0, CHAIN_1 = ([estimator(STATES[:10**e], k) for e in SIZES] for k in (0, 1))
RATES = h(0.1), 0.8 * h(0.1) + 0.2 * h(0.4)
for got, want in ((COIN_LZ, (0.7600, 0.6599, 0.5832, 0.5580)), (COIN_0, (0.5112, 0.4924, 0.4663, 0.4683)),
                  (CHAIN_LZ, (0.9230, 0.7842, 0.7052, 0.6758)), (CHAIN_0, (0.8053, 0.7541, 0.7211, 0.7219)),
                  (CHAIN_1, (0.6322, 0.5938, 0.5667, 0.5691)), (RATES, (0.4690, 0.5694))):
    assert all(abs(a - b) < 1e-4 for a, b in zip(got, want))

ALT = ("Two panels over the axis from a thousand to a million letters. Left: the points fall from 0.76 to 0.56. The "
       "circles fall from 0.51 to 0.47 and lie on the dashed line at 0.469 from a hundred thousand letters on. Right: "
       "the points fall from 0.92 to 0.68. The circles fall from 0.81 to 0.72, and the points are below them from a "
       "hundred thousand letters on. The squares fall from 0.63 to the dashed line at 0.569.")


@figure("p5-lziv-rate", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def rates(a, b):
    for c, rate, points, circles in ((a, RATES[0], COIN_LZ, COIN_0), (b, RATES[1], CHAIN_LZ, CHAIN_0)):
        c.axes(2.7, 6.2, 0.4, 0.95, xlabel="n", ylabel="", xticks=SIZES, xticklabels=[f"10^{e}" for e in SIZES],
               yticks=[0.5, 0.6, 0.7, 0.8, 0.9], origin=(2.7, 0.4), over=0.03, zero="")
        c.segment((2.7, rate), (6.2, rate), color="ink", width=0.8, dash="dashed")
        c.path(list(zip(SIZES, points)), color="accent", width=0.5)
        c.path(list(zip(SIZES, circles)), color="muted", width=0.5)
        for p in zip(SIZES, circles):
            c.point(p, color="ink", hollow=True, r=1.9)
        for p in zip(SIZES, points):
            c.point(p, color="accent", r=2.0)
    b.path(list(zip(SIZES, CHAIN_1)), color="muted", width=0.5)
    for e, y in zip(SIZES, CHAIN_1):
        b.polygon([(e - 0.05, y - 0.011), (e + 0.05, y - 0.011), (e + 0.05, y + 0.011), (e - 0.05, y + 0.011)],
                  color="ink", width=0.6, fill="white")
    a.caption, b.caption = "coin", "chain"
