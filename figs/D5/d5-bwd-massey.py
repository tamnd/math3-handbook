"""D5, Chapter 8, fig:bwd-massey. The linear complexity profile of the first 30 binary digits of pi - 3.

The program runs the Berlekamp-Massey algorithm over F_2 and checks each change against the rule L -> M + 1 - L.
"""

from mhb.figlib import FULL, figure

DIGITS = [int(b) for b in format(int(0.14159265358979312 * 2**30), "030b")]
assert DIGITS[:8] == [0, 0, 1, 0, 0, 1, 0, 0]


def profile(s):
    c, b, length, m, out = 1, 1, 0, 1, []  # polynomials over F_2 are bit strings
    for j in range(len(s)):
        d = sum(s[j - i] for i in range(min(c.bit_length(), j + 1)) if c >> i & 1) % 2
        if d and 2 * length <= j:
            c, b, length, m = c ^ b << m, c, j + 1 - length, 1
        else:
            c, m = c ^ (b << m if d else 0), m + 1
        out.append(length)
    return out


L = profile(DIGITS)
assert L == [0, 0, 3, 3, 3, 3, 3, 3, 6, 6, 6, 6, 6, 8, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 13, 15, 15, 15]
for j in range(1, 30):
    assert L[j] in (L[j - 1], j + 1 - L[j - 1])

ALT = (f"A staircase for M = 1 to 30 with the heights {', '.join(map(str, L))}. It stays near the dashed line M/2. The 30 "
       "binary digits stand below the axis.")


@figure("d5-bwd-massey", size=(FULL, 2.9), aspect="auto", alt=ALT)
def draw(c):
    for y in range(0, 16, 5):
        c.segment((0, y), (30, y), color="light", width=0.5)
        c.label((-0.3, y), str(y), pos="left", size="scriptsize", color="muted")
    c.segment((0, 0), (30, 15), color="muted", width=0.8, dash="dashed")
    pts = []
    for j, h in enumerate(L):
        pts += [(j, h), (j + 1, h)]
        c.label((j + 0.5, -1.0), str(DIGITS[j]), pos="center", size="scriptsize", gap=0)
    c.path(pts, color="accent", width=1.3)
    for m in range(5, 31, 5):
        c.label((m - 0.5, -2.3), str(m), pos="center", size="scriptsize", gap=0, color="muted")
    c.label((-0.3, -1.0), r"s_{M-1}", pos="left", size="scriptsize")
    c.label((-0.3, -2.3), "M", pos="left", size="scriptsize", color="muted")
    c.label((22, 13.6), "L", pos="center", size="footnotesize", color="accent", gap=0)
    c.label((29.2, 13.0), "M/2", pos="center", size="footnotesize", color="muted", gap=0)
