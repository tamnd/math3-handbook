"""C9, Chapter 3, fig:symc-diffusion. One changed byte and its spread through two rounds of AES.

Two blocks that differ in one byte go through two rounds with the round keys of FIPS 197, Appendix A.1. The program
prints the differences of the two states and asserts that 4 bytes differ after one round and 16 after two.
"""

from mhb.figlib import figure, style, tint


def mul(a, b):
    p = 0
    while b:
        if b & 1:
            p ^= a
        a = a << 1 ^ (0x11B if a & 0x80 else 0)
        b >>= 1
    return p


def sbox(x):
    inv = next((y for y in range(256) if mul(x, y) == 1), 0)
    r = inv
    for j in range(1, 5):
        r ^= (inv << j | inv >> 8 - j) & 0xFF
    return r ^ 0x63


S = [sbox(x) for x in range(256)]
assert S[0] == 0x63 and S[0x53] == 0xED
KEYS = [bytes.fromhex(k) for k in ("2b7e151628aed2a6abf7158809cf4f3c", "a0fafe1788542cb123a339392a6c7605",
                                   "f2c295f27a96b9435935807a7359f67f")]


def sub_shift(s):
    return [S[s[(i + 4 * (i % 4)) % 16]] for i in range(16)]


def mix_key(s, k):
    out = []
    for c in range(0, 16, 4):
        a = s[c:c + 4]
        out += [mul(2, a[i]) ^ mul(3, a[(i + 1) % 4]) ^ a[(i + 2) % 4] ^ a[(i + 3) % 4] for i in range(4)]
    return [x ^ y for x, y in zip(out, k)]


def run(block):
    s0 = [x ^ y for x, y in zip(block, KEYS[0])]
    s1 = mix_key(sub_shift(s0), KEYS[1])
    s2 = sub_shift(s1)
    return s0, s1, s2, mix_key(s2, KEYS[2])


M = bytes.fromhex("3243f6a8885a308d313198a2e0370734")
A, B = run(M), run(bytes([M[0] ^ 1]) + M[1:])
D = [[x ^ y for x, y in zip(p, q)] for p, q in zip(A, B)]
assert bytes(A[1]).hex() == "a49c7ff2689f352b6b5bea43026a5049"
assert [sum(x > 0 for x in d) for d in D] == [1, 4, 4, 16]
WORDS = ("start", "after round 1", "after ShiftRows", "after round 2")

ALT = ("Four squares of four by four bytes that show the difference of two states. In the first only the byte in the "
       "corner at the top left differs. In the second the first column is shaded, four bytes. In the third the four "
       "shaded bytes lie in four different columns. In the last all sixteen bytes are shaded.")


@figure("c9-symc-diffusion", size=(5.2, 1.45), panels=4, alt=ALT)
def diffusion(*cs):
    for c, d, words in zip(cs, D, WORDS):
        c.view(-0.1, 4.1, -0.1, 4.1)
        for i, v in enumerate(d):
            x, y = i // 4, 3 - i % 4
            c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="muted", width=style.CONSTR,
                      fill=tint("accent", 0.65) if v else "white")
            if v:
                c.label((x + 0.5, y + 0.5), rf"\mathtt{{{v:02x}}}", pos="center", size="scriptsize")
        c.caption = words
