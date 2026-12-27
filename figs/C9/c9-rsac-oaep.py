"""C9, Chapter 5, fig:rsac-oaep. The two rounds of OAEP.

The left rail carries the k - k0 bits of m || 0^k1, the right rail the k0 bits of r. The first round adds G(r) to the
left rail and gives s; the second round adds H(s) to the right rail and gives t. The program checks the drawing on
toy sizes k = 10, k0 = 4, k1 = 2, for twenty choices of random functions G and H: the two rounds are a bijection of
the strings of k bits, decoding gives m back, and exactly a fraction 2^-k1 of all pairs (s, t) passes the check of
the k1 zero bits.
"""

import random

from mhb.figlib import figure, style, tint

K, K0, K1 = 10, 4, 2
KL = K - K0
RNG = random.Random(5)
for _ in range(20):
    g = [RNG.randrange(1 << KL) for _ in range(1 << K0)]
    h = [RNG.randrange(1 << K0) for _ in range(1 << KL)]
    images = set()
    for left in range(1 << KL):
        for r in range(1 << K0):
            s = left ^ g[r]
            t = r ^ h[s]
            images.add((s, t))
            back = t ^ h[s]
            assert back == r and s ^ g[back] == left
    assert len(images) == 1 << K
    passing = sum(1 for s in range(1 << KL) for t in range(1 << K0) if (s ^ g[t ^ h[s]]) % (1 << K1) == 0)
    assert passing == (1 << K) >> K1

ALT = ("Two vertical rails. The left rail starts with the block m followed by k1 zero bits and ends with s. The right "
       "rail starts with the random string r and ends with t. In the first round a box G reads r from the right rail "
       "and its output is added to the left rail, which then carries s. In the second round a box H reads s from the "
       "left rail and its output is added to the right rail, which then carries t. At the bottom the string s "
       "followed by t goes into the permutation f, and the result is the ciphertext c.")


def xor(c, p):
    x, y = p
    c.circle(p, 0.4, color="ink")
    c.segment((x - 0.4, y), (x + 0.4, y), width=style.AXIS)
    c.segment((x, y - 0.4), (x, y + 0.4), width=style.AXIS)


@figure("c9-rsac-oaep", size=(4.0, 3.1), aspect="auto", alt=ALT)
def oaep(c):
    c.view(0.2, 13.4, -1.2, 10.4)
    lx, rx = 4.0, 11.5
    top, low = 8.9, 1.3
    # the blocks at the top and at the bottom
    c.rounded_rect(0.6, top, 7.4, top + 1.2, 0.15, color="ink")
    c.rounded_rect(10.0, top, 13.0, top + 1.2, 0.15, fill=tint("accent", 0.85), color="accent")
    c.label((lx, top + 0.6), r"m \,\|\, 0^{k_1}", pos="center", size="footnotesize")
    c.label((rx, top + 0.6), r"r", pos="center", size="footnotesize")
    c.rounded_rect(0.6, low - 1.2, 7.4, low, 0.15, color="ink")
    c.rounded_rect(10.0, low - 1.2, 13.0, low, 0.15, color="ink")
    c.label((lx, low - 0.6), r"s", pos="center", size="footnotesize")
    c.label((rx, low - 0.6), r"t", pos="center", size="footnotesize")
    # the rails, with an xor on each
    y1, y2 = 6.2, 3.6
    c.arrow((lx, top), (lx, y1 + 0.4))
    c.arrow((lx, y1 - 0.4), (lx, low))
    c.arrow((rx, top), (rx, y2 + 0.4))
    c.arrow((rx, y2 - 0.4), (rx, low))
    xor(c, (lx, y1))
    xor(c, (rx, y2))
    # round 1: G reads r and changes the left rail
    gx = 7.75
    c.rounded_rect(gx - 0.9, y1 - 0.7, gx + 0.9, y1 + 0.7, 0.2, fill=tint("accent", 0.85), color="accent")
    c.label((gx, y1), "G", pos="center")
    c.point((rx, y1))
    c.arrow((rx, y1), (gx + 0.9, y1))
    c.arrow((gx - 0.9, y1), (lx + 0.4, y1))
    # round 2: H reads s and changes the right rail
    c.rounded_rect(gx - 0.9, y2 - 0.7, gx + 0.9, y2 + 0.7, 0.2, fill=tint("accent", 0.85), color="accent")
    c.label((gx, y2), "H", pos="center")
    c.point((lx, y2))
    c.arrow((lx, y2), (gx - 0.9, y2))
    c.arrow((gx + 0.9, y2), (rx - 0.4, y2))
    c.label((lx, y1 + 1.2), r"k - k_0 \text{ bits}", pos="left", size="scriptsize")
    c.label((rx, y1 + 1.2), r"k_0 \text{ bits}", pos="right", size="scriptsize")
    c.label((6.8, -0.9), r"c = f(s \,\|\, t)", pos="below", size="footnotesize")
