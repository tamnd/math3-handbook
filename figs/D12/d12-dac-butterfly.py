"""D12, Chapter 3, fig:dac-butterfly. The butterfly network of the FFT for n = 8.

The inputs a_0, ..., a_7 enter on the left in bit-reversed order: a_0, a_4, a_2, a_6, a_1, a_5, a_3, a_7. Stage s
(s = 1, 2, 3) joins the wires k and k + m/2 of each block of m = 2^s wires by a butterfly (u, t) -> (u + w t, u - w t),
with w = omega_m^k, the k-th power of the m-th root of unity. The outputs y_0, ..., y_7 leave in their natural order on
the right. The method: the program runs the network on a random complex vector (seed 5) and checks that its outputs
agree with the direct sums y_k = sum_j a_j omega^(jk) to 1e-12, and that the order of the inputs is the bit reversal
of 0, ..., 7.
"""

import cmath
import math
import random

from mhb.figlib import FULL, figure, style, tint

N = 8


def rev(i, bits=3):
    return int(format(i, f"0{bits}b")[::-1], 2)


ORDER = [rev(i) for i in range(N)]
assert ORDER == [0, 4, 2, 6, 1, 5, 3, 7]

rnd = random.Random(5)
A = [complex(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in range(N)]
x = [A[j] for j in ORDER]
STAGES = []
m = 2
while m <= N:
    pairs = []
    for b in range(0, N, m):
        for k in range(m // 2):
            w = cmath.exp(2j * math.pi * k / m)
            u, t = x[b + k], w * x[b + k + m // 2]
            x[b + k], x[b + k + m // 2] = u + t, u - t
            pairs.append((b + k, b + k + m // 2, k, m))
    STAGES.append(pairs)
    m *= 2
Y = [sum(A[j] * cmath.exp(2j * math.pi * j * k / N) for j in range(N)) for k in range(N)]
assert max(abs(p - q) for p, q in zip(x, Y)) < 1e-12

ALT = ("Eight horizontal wires. On the left they carry a_0, a_4, a_2, a_6, a_1, a_5, a_3 and a_7 from top to bottom; "
       "on the right they carry y_0 to y_7 in order. Three stages of crossing lines join pairs of wires: in the first "
       "stage neighbours, in the second wires two apart, in the third wires four apart. Each crossing is a "
       "butterfly, and the lower wire of each butterfly is marked with its power of omega.")

DX = 2.2
DY = 0.5


def Y_(i):
    return -i * DY


@figure("d12-dac-butterfly", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def butterfly(c):
    for i in range(N):
        c.segment((0, Y_(i)), (3 * DX + 0.6, Y_(i)), color="muted", width=style.CTRL)
        c.label((0, Y_(i)), r"a_{%d}" % ORDER[i], pos="left", size="footnotesize", gap=3)
        c.label((3 * DX + 0.6, Y_(i)), r"y_{%d}" % i, pos="right", size="footnotesize", gap=3)
    for s, pairs in enumerate(STAGES):
        x0, x1 = 0.3 + s * DX, 0.3 + s * DX + DX * 0.7
        for top, bot, k, m in pairs:
            col = "accent" if s == 2 and k == 1 else "ink"
            c.segment((x0, Y_(top)), (x1, Y_(bot)), color=col, width=style.CTRL)
            c.segment((x0, Y_(bot)), (x1, Y_(top)), color=col, width=style.CTRL)
            c.point((x0, Y_(bot)), color=col, r=1.3)
            c.point((x0, Y_(top)), color=col, r=1.3)
            c.label((x0, Y_(bot)), r"\omega_{%d}^{%d}" % (m, k),
                    pos="below left" if s == 2 else "below right", size="tiny", gap=1.5,
                    color=col)
        c.label(((x0 + x1) / 2, Y_(0) + 0.15), r"m = %d" % (2 ** (s + 1)), pos="above", size="footnotesize",
                gap=2)
