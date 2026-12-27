"""P5, Chapter 6, fig:lziv-parsing. The phrases of 300 flips of a coin: their letters and the bits that they cost.

The flips come from the generator of examples/P5/universal with the seed 1 and the chance 0.1. Phrase j costs one bit
for the new letter and the least whole number that is at least log j for the pointer. The last phrase is an old one.
"""

from mhb.figlib import FULL, figure, tint

N, CHANCE = 300, 0.1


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


def parse(x):
    """The pairs (letters, bits) of the phrases."""
    seen, w, out = set(), (), []
    for bit in x:
        w += (bit,)
        if w not in seen:
            out.append((len(w), len(seen).bit_length() + 1))      # the pointer of phrase j has the bits of j - 1
            seen.add(w)
            w = ()
    if w:
        out.append((len(w), len(seen).bit_length()))
    return out


PHRASES = parse(coin(1, N, CHANCE))
LETTERS, BITS = [n for n, _ in PHRASES], [b for _, b in PHRASES]
assert sum(LETTERS) == N
assert len(PHRASES) == 47 and sum(BITS) == 265 and PHRASES[-1] == (4, 6)
assert LETTERS[:8] == [1, 2, 3, 4, 5, 6, 1, 4] and max(LETTERS) == 14
assert sum(n > b for n, b in PHRASES) == 26 and sum(n < b for n, b in PHRASES) == 15

ALT = ("A row of 47 blocks over the axis from n = 0 to n = 300. Each block is as high as it is wide. The first six "
       "have the heights 1, 2, 3, 4, 5, 6. Later ones change between low blocks of 1 to 5 letters and high ones of "
       "up to 14 letters. A line rises in steps from 1 at the left to 7 near the right end, and falls to 6 at the "
       "last block. The higher blocks are above it.")


@figure("p5-lziv-parsing", size=(FULL, 2.2), aspect="auto", alt=ALT)
def parsing(c):
    top = max(LETTERS + BITS)
    x, line = 0, []
    for letters, cost in PHRASES:
        c.polygon([(x, 0), (x + letters, 0), (x + letters, letters), (x, letters)], fill=tint("accent", 0.75),
                  color="accent", width=0.5)
        line += [(x, cost), (x + letters, cost)]
        x += letters
    c.axes(0, N + 6, 0, top, xlabel="n", ylabel="", xticks=[50, 100, 150, 200, 250, 300], yticks=[5, 10], over=0.6)
    c.path(line, color="ink", width=1.0)
