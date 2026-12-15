"""F1, Chapter 8, fig:base-two-blocks. Thirteen as blocks of 8, 4, 2 and 1.

13 = 1 * 8 + 1 * 4 + 0 * 2 + 1 * 1, so 13 is 1101 in base 2. Each block of size 2^k is two blocks of size 2^(k-1)
side by side; a block that is not used is drawn dashed, and its digit is 0. The method: the program finds the
digits by repeated division by 2 and checks that the blocks used add up to 13.
"""

from mhb.figlib import figure

N = 13
DIGITS = []
n = N
while n:
    DIGITS.append(n % 2); n //= 2
DIGITS = DIGITS[::-1]
assert DIGITS == [1, 1, 0, 1]
assert sum(d * 2 ** (len(DIGITS) - 1 - i) for i, d in enumerate(DIGITS)) == N

# block of size 2^k as w by h unit cells
SHAPE = {3: (4, 2), 2: (2, 2), 1: (1, 2), 0: (1, 1)}

ALT = ("Four blocks of unit squares: 8 squares, 4 squares, a dashed block of 2 squares, and 1 square. Under them the "
       "place values 2 cubed, 2 squared, 2 and 1, and the digits 1, 1, 0, 1.")


@figure("f1-base-two-blocks", size=(3.6, 1.55), alt=ALT)
def blocks(c):
    x = 0.0
    for i, d in enumerate(DIGITS):
        k = len(DIGITS) - 1 - i
        w, h = SHAPE[k]
        for a in range(w):
            for b in range(h):
                c.polygon([(x + a, b), (x + a + 1, b), (x + a + 1, b + 1), (x + a, b + 1)],
                          fill="accent!35" if d else None, color="ink" if d else "muted",
                          width=0.6, dash="solid" if d else "dashed")
        c.label((x + w / 2, 0), f"2^{k}" if k > 1 else ("2" if k == 1 else "1"), pos="below", size="footnotesize",
                gap=4)
        c.label((x + w / 2, -0.75), str(d), pos="below", color="accent" if d else "ink", size="normalsize", gap=4)
        x += w + 0.8
    c.text((-0.5, -0.6), "place", pos="left", size="scriptsize")
    c.text((-0.5, -1.35), "digit", pos="left", size="scriptsize")
