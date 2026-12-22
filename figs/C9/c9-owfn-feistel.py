"""C9, Chapter 2, fig:owfn-feistel. Three Feistel rounds and the two collisions that the proof excludes.

The halves run on two rails, so no wires cross. The program checks on all 256 blocks with halves of 4 bits, for
twenty choices of random round functions, that the drawing computes the network: X = L + f1(R), Y = R + f2(X),
Z = X + f3(Y), and the output of the three rounds is (Y, Z).
"""

import random

from mhb.figlib import figure, style, tint

RNG = random.Random(1)
for _ in range(20):
    f = [[RNG.randrange(16) for _ in range(16)] for _ in range(3)]
    for block in range(256):
        left, right = block >> 4, block & 15
        x = left ^ f[0][right]
        y = right ^ f[1][x]
        z = x ^ f[2][y]
        a, b = left, right
        for g in f:
            a, b = b, a ^ g[b]
        assert (a, b) == (y, z)

ALT = ("Two horizontal rails, L above and R below. The box f1 takes R from the lower rail and adds its value to the "
       "upper rail, which then carries X. The box f2 takes X and adds its value to the lower rail, which then carries "
       "Y. The box f3 takes Y and adds its value to the upper rail, which then carries Z. Under the drawing stands that "
       "two equal values of X or two equal values of Y are the bad event.")


@figure("c9-owfn-feistel", size=(5.0, 2.0), aspect="auto", alt=ALT)
def ladder(c):
    c.view(-1.2, 19.4, -2.2, 5.6)
    top, low = 4.6, 0.4
    xs = (3, 9, 15)
    c.label((-0.1, top), "L", pos="left")
    c.label((-0.1, low), "R", pos="left")
    for y, stops in ((top, (3, 15)), (low, (9,))):
        x = 0.0
        for s in stops:
            c.segment((x, y), (s - 0.4, y))
            x = s + 0.4
        c.arrow((x, y), (18.2, y))
    for i, x in enumerate(xs):
        src, dst = (low, top) if i % 2 == 0 else (top, low)
        d = 1 if dst > src else -1
        c.circle((x, dst), 0.4, color="ink")
        c.segment((x - 0.4, dst), (x + 0.4, dst), width=style.AXIS)
        c.segment((x, dst - 0.4), (x, dst + 0.4), width=style.AXIS)
        c.rounded_rect(x - 1.0, 1.75, x + 1.0, 3.25, 0.2, fill=tint("accent", 0.85), color="accent")
        c.label((x, 2.5), f"f_{i + 1}", pos="center")
        mid = 2.5
        c.arrow((x, src), (x, mid - 0.75 * d))
        c.arrow((x, mid + 0.75 * d), (x, dst - 0.4 * d))
        c.point((x, src))
    c.label((6.0, top), "X", pos="above", color="accent")
    c.label((12.0, low), "Y", pos="below", color="accent")
    c.label((18.3, top), "Z", pos="right")
    c.label((18.3, low), "Y", pos="right")
    c.text((9, -0.9), "bad: two queries with the same X, or two with the same Y", pos="below", size="footnotesize")
