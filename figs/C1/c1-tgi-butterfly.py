"""C1, Chapter 5, fig:tgi-butterfly. The butterfly diagram of the FFT of length 8.

The inputs enter in bit-reversed order (left) and the outputs F_0, ..., F_7 leave in natural order (right). Stage s
(s = 1, 2, 3) combines pairs at distance 2^{s-1}. The program builds the diagram from the loops of the iterative
FFT, checks that it has 3 stages of 4 butterflies, and runs it on a random vector to check that the wiring gives
the transform.
"""

import numpy as np

from _tgi import bit_reverse, dft
from mhb.figlib import FULL, figure, style

N, STAGES = 8, 3
REV = bit_reverse(N)
BUTTERFLIES = []          # (stage, top row, bottom row, twiddle exponent k of w_m^k with m = 2^stage)
for s in range(1, STAGES + 1):
    m = 2 ** s
    for start in range(0, N, m):
        for k in range(m // 2):
            BUTTERFLIES.append((s, start + k, start + k + m // 2, k, m))
assert len(BUTTERFLIES) == STAGES * N // 2

v = np.random.default_rng(5).standard_normal(N) + 0j
a = v[REV].copy()
for s, top, bot, k, m in BUTTERFLIES:
    t = np.exp(-2j * np.pi * k / m) * a[bot]
    a[top], a[bot] = a[top] + t, a[top] - t
assert np.abs(a - dft(v)).max() < 1e-13

ALT = ("A diagram with four columns of eight dots. The left column is labelled f_0, f_4, f_2, f_6, f_1, f_5, f_3, "
       "f_7 from top to bottom, and the right column F_0 to F_7. Between each pair of columns, crossing lines join "
       "pairs of rows: neighbours in stage 1, rows two apart in stage 2 and rows four apart in stage 3. One "
       "butterfly of stage 3, joining rows 1 and 5 with the factor w_8^1, is drawn in the accent colour.")

DX = 1.6


@figure("c1-tgi-butterfly", size=(FULL, 2.6), aspect="equal", alt=ALT)
def butterfly(c):
    def node(col, row):
        return (col * DX, -0.42 * row)

    for s, top, bot, k, m in BUTTERFLIES:
        hot = (s == 3 and top == 1)
        col = "accent" if hot else "muted"
        w = style.VECTOR if hot else style.CONSTR
        for r0 in (top, bot):
            for r1 in (top, bot):
                c.segment(node(s - 1, r0), node(s, r1), color=col, width=w)
        if k and (s < 3 or hot):
            p, q = np.array(node(s - 1, bot)), np.array(node(s, bot))
            c.label(tuple(p + 0.22 * (q - p)), f"w_{{{m}}}^{{{k}}}", pos="below", size="scriptsize",
                    color="accent" if hot else "ink", gap=1, halo=True)
    for col in range(STAGES + 1):
        for row in range(N):
            c.point(node(col, row), r=1.5)
    for row in range(N):
        c.label(node(0, row), f"f_{{{REV[row]}}}", pos="left", size="footnotesize", gap=3)
        c.label(node(STAGES, row), f"F_{{{row}}}", pos="right", size="footnotesize", gap=3)
    for s in range(1, STAGES + 1):
        c.text(((s - 0.5) * DX, -0.42 * N + 0.05), f"stage {s}", pos="center", size="footnotesize")
