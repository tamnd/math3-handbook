"""N16, Chapter 3, fig:bkh-maximal. The sums along one orbit, and the times at which a later sum is larger.

The map is the doubling map, and the orbit is exact, from 3000 random binary digits. The function has the values 0.75,
-0.75, 0.35 and -1.25 on the four quarters of [0, 1), with the integral -0.225, so the sums go down in the long run. The
program marks a time n if a sum up to the time 2900 is larger than the sum at n. It asserts that the sum increases over
each block of marked times.
"""

import random

from mhb.figlib import FULL, figure, tint

BITS, LAST, SHOW = 3000, 2900, 41
W = random.Random(166).getrandbits(BITS)
VALUES = (0.75, -0.75, 0.35, -1.25)
assert abs(sum(VALUES) / 4 + 0.225) < 1e-12
S = [0.0]
for n in range(LAST):
    S.append(S[-1] + VALUES[(W >> (BITS - 2 - n)) & 3])
LATER, top = [0.0] * len(S), float("-inf")
for n in range(len(S) - 1, -1, -1):
    LATER[n], top = top, max(top, S[n])
MARK = [LATER[n] > S[n] + 1e-9 for n in range(SHOW)]
BLOCKS, n = [], 0
while n < SHOW:
    if MARK[n]:
        a = n
        while MARK[n]:
            n += 1
        BLOCKS.append((a, n))
    else:
        n += 1
assert not MARK[-1] and all(S[b] > S[a] for a, b in BLOCKS)
assert BLOCKS == [(0, 23), (26, 27), (33, 35), (36, 40)]
assert max(S[200:]) < min(S[:SHOW])

ALT = ("A path of sums over 40 steps that goes up and down between 3.3 and -7.5. Four tinted strips cover the blocks "
       "of marked times. In each strip the path ends higher than it starts.")


@figure("n16-bkh-maximal", size=(FULL, 2.6), aspect="auto", alt=ALT)
def maximal(c):
    lo, hi = -8.4, 4.0
    for a, b in BLOCKS:
        c.polygon([(a, lo), (b, lo), (b, hi), (a, hi)], fill=tint("accent", 0.85), color=None, width=0)
        c.label((a, hi), "a", pos="above", gap=2, size="footnotesize")
        c.label((b, hi), "b", pos="above", gap=2, size="footnotesize")
    c.axes(-1, 42, lo, hi, xlabel="n", ylabel="", origin=(-1, lo), xticks=[0, 10, 20, 30, 40], yticks=[-6, -3, 0, 3],
           over=0.0)
    c.segment((-1, 0), (42, 0), color="light", width=0.5)
    c.polyline([(n, S[n]) for n in range(SHOW)], color="muted", width=0.7)
    for n in range(SHOW):
        c.point((n, S[n]), color="accent" if MARK[n] else "ink", r=1.5)
    c.label((21, 2.4), "S_n f(x)", pos="left", gap=8)
