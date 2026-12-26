"""P5, Chapter 6, fig:lziv-return. The time until a letter comes back, and the cost of pointers into a window.

Left: the law of the time from a 1 to the next 1 in the chain of Section 4.7, and the frequencies in 10^6 letters.
Right: 2000 words of n flips of a coin with the chance 0.1, each coded with the 100,000 flips before it. The texts come
from the generator of examples/P5/universal with the seed 1, and the program checks the numbers of its tests.
"""

import math

from mhb.figlib import FULL, figure, tint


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


LAST = 14
LAW = [0.6] + [0.4 * 0.9 ** (r - 2) * 0.1 for r in range(2, 400)]
assert abs(sum(LAW) - 1) < 1e-9 and abs(sum(r * w for r, w in enumerate(LAW, 1)) - 5) < 1e-9
ONES = [i for i, a in enumerate(chain(1, 10**6)) if a]
TIMES = [j - i for i, j in zip(ONES, ONES[1:])]
assert len(TIMES) == 199963 and max(TIMES) == 115 and abs(sum(TIMES) / len(TIMES) - 5.0008) < 1e-4
SEEN = [TIMES.count(r) / len(TIMES) for r in range(1, LAST + 1)]
assert all(abs(a - b) < 3e-3 for a, b in zip(SEEN, LAW))

SIZE, WORDS = 100000, 2000
TEXT = "".join(map(str, coin(1, 10**6, 0.1)))


def integer(k):
    """The length of the code word of the integer k."""
    d = k.bit_length()
    return d + 2 * d.bit_length() - 2


assert [integer(k) for k in (1, 2, 4, 1000)] == [1, 4, 5, 16]


def window(n):
    """The means of (log R)/n and of the length of the code word divided by n."""
    back = cost = 0
    for i in range(WORDS):
        at = SIZE + 449 * i
        old = TEXT.rfind(TEXT[at:at + n], at - SIZE, at + n - 1)
        r = at - old if old >= 0 else SIZE + 1
        back += math.log2(r)
        cost += integer(r) + (0 if old >= 0 else n)
    return back / WORDS / n, cost / WORDS / n


NS = (2, 4, 8, 12, 16)
MEANS = [window(n) for n in NS]
for (r, c), (want_r, want_c) in zip(MEANS, ((0.373, 1.197), (0.375, 0.928), (0.394, 0.810), (0.409, 0.759),
                                            (0.418, 0.741))):
    assert abs(r - want_r) < 6e-4 and abs(c - want_c) < 6e-4
H = -0.1 * math.log2(0.1) - 0.9 * math.log2(0.9)

ALT = ("Two panels. Left: bars over r = 1 to 14. The first bar has the height 0.6, the second one 0.04, and the next "
       "ones get slowly lower. A point lies at the top of each bar. Right: five circles over n = 2, 4, 8, 12, 16 fall "
       "from 1.20 to 0.74, first fast and then slowly. Five points rise from 0.37 to 0.42. A dashed horizontal line at "
       "0.469 lies between the circles and the points.")


@figure("p5-lziv-return", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def returns(a, b):
    for r in range(1, LAST + 1):
        a.polygon([(r - 0.35, 0), (r + 0.35, 0), (r + 0.35, LAW[r - 1]), (r - 0.35, LAW[r - 1])], color="accent",
                  width=0.5, fill=tint("accent", 0.75))
    a.axes(0, LAST + 0.8, 0, 0.65, xlabel="r", ylabel="", xticks=[1, 5, 10], yticks=[0.2, 0.4, 0.6], over=0.03)
    for r, y in enumerate(SEEN, 1):
        a.point((r, y), color="ink", r=1.5)
    b.axes(0, 17, 0, 1.25, xlabel="n", ylabel="", xticks=NS, yticks=[0.469, 1], over=0.06)
    b.segment((0, H), (17, H), color="ink", width=0.8, dash="dashed")
    for n, (r, c) in zip(NS, MEANS):
        b.point((n, r), color="accent", r=2.0)
        b.point((n, c), color="ink", hollow=True, r=1.9)
    a.caption, b.caption = "the letter 1", "words of $n$ letters"
