"""C9, Chapter 3, fig:symc-two-time. Two pictures under one pad, and the xor of the two ciphertexts.

The pictures, a house and a key, are drawn on a grid of 48 by 32 pixels, and the pad has one random bit for each
pixel. The program asserts that the xor of the ciphertexts equals the xor of the pictures, and that each ciphertext
has between 45 and 55 percent of dark pixels.
"""

import random

from mhb.figlib import figure

W, H = 48, 32


def house(x, y):
    roof = 15 <= y < 27 and abs(x - 16) <= 26 - y
    wall = 3 <= y < 15 and 7 <= x < 26
    door = 3 <= y < 10 and 14 <= x < 19
    return int((roof or wall) and not door)


def key(x, y):
    d = (x - 37) ** 2 + (y - 11) ** 2
    ring = 14 <= d <= 64
    shaft = 3 <= x < 30 and 9 <= y < 13
    teeth = (3 <= x < 6 or 9 <= x < 12) and 4 <= y < 9
    return int(ring or shaft or teeth)


RNG = random.Random(3)
A = [[house(x, y) for x in range(W)] for y in range(H)]
B = [[key(x, y) for x in range(W)] for y in range(H)]
PAD = [[RNG.randrange(2) for _ in range(W)] for _ in range(H)]


def xor(p, q):
    return [[a ^ b for a, b in zip(r, s)] for r, s in zip(p, q)]


C1, C2 = xor(A, PAD), xor(B, PAD)
SUM = xor(C1, C2)
assert SUM == xor(A, B)
for c in (C1, C2):
    assert 0.45 < sum(map(sum, c)) / (W * H) < 0.55

ALT = ("Three square grids of dark and white pixels. The first two look like random noise. In the third the outlines "
       "of a house and of a key lie over each other, and the pixels where both pictures are dark have become white.")


def pixels(c, bits, color):
    rows = []
    for row in bits:
        runs, x = [], 0
        while x < W:
            s = x
            while x < W and row[x] == row[s]:
                x += 1
            if row[s]:
                runs.append((s, x))
        rows.append(runs)
    for y, runs in enumerate(rows):
        for run in runs:
            if y and run in rows[y - 1]:
                continue
            top = y + 1
            while top < H and run in rows[top]:
                top += 1
            s, x = run
            c.polygon([(s, y), (x, y), (x, top), (s, top)], fill=color, color=None)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="muted", width=0.5)


@figure("c9-symc-two-time", size=(5.3, 1.45), panels=3, aspect="auto", alt=ALT)
def two_time(a, b, c):
    for cv, bits, color, words in ((a, C1, "ink", "first ciphertext"), (b, C2, "ink", "second ciphertext"),
                                   (c, SUM, "accent", "their xor")):
        cv.view(-0.5, W + 0.5, -0.5, H + 0.5)
        pixels(cv, bits, color)
        cv.caption = words
