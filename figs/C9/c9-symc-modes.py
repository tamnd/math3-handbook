"""C9, Chapter 3, fig:symc-modes. A drawing encrypted block by block and in counter mode, with AES-128.

The drawing has 72 by 48 pixels of 2 bytes, 0000 for white and ffff for dark. A block holds 4 by 2 pixels. A pixel of a
ciphertext is dark if its first bit is 1. The program checks its AES with the vector of FIPS 197, Appendix C.1, and
asserts the numbers of different blocks that the text states: 26 in the drawing and block by block, 432 in counter mode.
"""

from mhb.figlib import figure

W, H, BW, BH = 72, 48, 4, 2


def mul(a, b):
    p = 0
    while b:
        if b & 1:
            p ^= a
        a = (a << 1) ^ (0x11B if a & 0x80 else 0)
        b >>= 1
    return p


def sub(a):
    b = next((y for y in range(256) if mul(a, y) == 1), 0)
    r = 0x63
    for j in range(5):
        r ^= (b << j | b >> (8 - j)) & 255
    return r


S = [sub(a) for a in range(256)]


def expand(key):
    w, c = [list(key[i:i + 4]) for i in range(0, 16, 4)], 1
    for i in range(4, 44):
        t = w[i - 1]
        if i % 4 == 0:
            t = [S[x] for x in t[1:] + t[:1]]
            t[0] ^= c
            c = mul(c, 2)
        w.append([x ^ y for x, y in zip(w[i - 4], t)])
    return [sum(w[i:i + 4], []) for i in range(0, 44, 4)]


def aes(rk, block):
    s = [a ^ b for a, b in zip(block, rk[0])]
    for r in range(1, 11):
        s = [S[s[(i + 4 * (i % 4)) % 16]] for i in range(16)]
        if r < 10:
            s = [mul(2, s[i]) ^ mul(3, s[i - i % 4 + (i + 1) % 4]) ^ s[i - i % 4 + (i + 2) % 4]
                 ^ s[i - i % 4 + (i + 3) % 4] for i in range(16)]
        s = [a ^ b for a, b in zip(s, rk[r])]
    return bytes(s)


assert aes(expand(bytes(range(16))), bytes.fromhex("00112233445566778899aabbccddeeff")).hex() == "69c4e0d86a7b0430d8cdb78070b4c55a"

# With this key the blocks of white and of dark pixels have different shades. Other keys show the drawing less clearly.
KEY = expand(b"\xc1" + bytes(15))


def drawing(x, y):
    roof = 24 <= y < 41 and abs(x - 25) <= 41 - y
    wall = 6 <= y < 24 and 12 <= x < 38
    door = 6 <= y < 17 and 21 <= x < 29
    crown = (x - 56) ** 2 + (y - 29) ** 2 <= 110
    trunk = 6 <= y < 20 and 54 <= x < 58
    return int(((roof or wall) and not door) or crown or trunk or 4 <= y < 6)


PIC = [[drawing(x, y) for x in range(W)] for y in range(H)]
CELLS = [(x, y) for y in range(0, H, BH) for x in range(0, W, BW)]


def block(x, y):
    return b"".join(b"\xff\xff" if PIC[y + j][x + i] else b"\0\0" for j in range(BH) for i in range(BW))


PLAIN = [block(x, y) for x, y in CELLS]
ECB = [aes(KEY, m) for m in PLAIN]
CTR = [bytes(a ^ b for a, b in zip(m, aes(KEY, bytes(12) + i.to_bytes(4, "big")))) for i, m in enumerate(PLAIN)]


def show(blocks):
    out = [[0] * W for _ in range(H)]
    for (x, y), c in zip(CELLS, blocks):
        for j in range(BH):
            for i in range(BW):
                out[y + j][x + i] = c[2 * (BW * j + i)] >> 7
    return out


print(len(PLAIN), len(set(PLAIN)), len(set(ECB)), len(set(CTR)))
assert show(PLAIN) == PIC
assert len(PLAIN) == len(set(CTR)) == 432
assert len(set(PLAIN)) == len(set(ECB)) == 26

ALT = ("Three grids of dark and white pixels. The first is a drawing of a house and a tree. In the second the house and "
       "the tree are still easy to see, as areas with a regular pattern on another pattern. The third looks like noise.")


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


@figure("c9-symc-modes", size=(5.3, 1.45), panels=3, aspect="auto", alt=ALT)
def modes(a, b, c):
    for cv, bits, color, words in ((a, PIC, "accent", "the drawing"), (b, show(ECB), "ink", "block by block"),
                                   (c, show(CTR), "ink", "counter mode")):
        cv.view(-0.5, W + 0.5, -0.5, H + 0.5)
        pixels(cv, bits, color)
        cv.caption = words
