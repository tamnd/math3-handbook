"""N8, Chapter 9, fig:fagr-butterfly. The butterflies of the radix-2 transform on 8 points.

The numbers a_0, ..., a_7 enter on the left in the order 0, 4, 2, 6, 1, 5, 3, 7, and the sums A_k = sum_j a_j w^(-jk),
with w = e^(2 pi i/8), leave on the right in the order 0, ..., 7. In the stage with half length m = 1, 2, 4 each butterfly
takes (u, v) to (u + t, u - t) with t = e^(-2 pi i k/(2m)) v. The program runs the network on the numbers j^2 + 1 + ij
and compares it with the direct sums, and counts 12 butterflies. One butterfly of the last stage is drawn heavier.
"""

import cmath
import math

from mhb.figlib import FULL, figure, style

N = 8
ORDER = [int(format(j, "03b")[::-1], 2) for j in range(N)]
assert ORDER == [0, 4, 2, 6, 1, 5, 3, 7]
a = [complex(j * j + 1, j) for j in range(N)]
x = [a[j] for j in ORDER]
STAGES = []
for m in (1, 2, 4):
    pairs = []
    for s in range(0, N, 2 * m):
        for k in range(m):
            u, t = x[s + k], cmath.exp(-2j * math.pi * k / (2 * m)) * x[s + k + m]
            x[s + k], x[s + k + m] = u + t, u - t
            pairs.append((s + k, s + k + m, k))
    STAGES.append((m, pairs))
A = [sum(a[j] * cmath.exp(-2j * math.pi * j * k / N) for j in range(N)) for k in range(N)]
assert max(abs(p - q) for p, q in zip(x, A)) < 1e-11
assert sum(len(p) for _, p in STAGES) == 12

ALT = ("Eight horizontal wires. They carry a_0, a_4, a_2, a_6, a_1, a_5, a_3 and a_7 from top to bottom at the left end "
       "and A_0 to A_7 in order at the right end. Three stages of crossings join pairs of wires: neighbours in the first "
       "stage, wires two apart in the second, wires four apart in the third. The lower wire of each crossing has a factor, "
       "a power of a root of unity of order 2, 4 or 8. The crossing of the wires 1 and 5 in the last stage is heavier.")


@figure("n8-fagr-butterfly", size=(FULL * 0.95, 2.9), aspect="auto", alt=ALT)
def butterfly(c):
    dx, dy = 2.6, 0.5
    end = 3 * dx + 0.3
    for i in range(N):
        c.segment((0, -i * dy), (end, -i * dy), color="muted", width=style.CTRL)
        c.label((0, -i * dy), f"a_{ORDER[i]}", pos="left", size="footnotesize", gap=3)
        c.label((end, -i * dy), f"A_{i}", pos="right", size="footnotesize", gap=3)
    for q, (m, pairs) in enumerate(STAGES):
        x0 = 0.75 + q * dx
        x1 = x0 + 1.5
        for top, low, k in pairs:
            hot = m == 4 and k == 1
            w = 1.3 if hot else style.CTRL
            col = "accent" if hot else "ink"
            c.segment((x0, -top * dy), (x1, -low * dy), color=col, width=w)
            c.segment((x0, -low * dy), (x1, -top * dy), color=col, width=w)
            for i in (top, low):
                c.point((x0, -i * dy), color=col, r=1.2)
                c.point((x1, -i * dy), color=col, r=1.2)
            c.label((x0, -low * dy), rf"\omega_{2 * m}^{{{-k if k else 0}}}", pos="above left", size="tiny", gap=1.2,
                    color=col)
        c.label(((x0 + x1) / 2, 0.12), f"m = {m}", pos="above", size="footnotesize", gap=2)
