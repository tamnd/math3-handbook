"""C6, Chapter 6, fig:tfrq-mdct. Three vectors of the basis of windowed cosines for N = 16.

phi_(m,k)[16 m + n] = sin(pi (n + 1/2)/32) sqrt(2/16) cos((pi/16)(n + 1/2 + 8)(k + 1/2)) for 0 <= n < 32. The program
checks that the vectors for m = 0, 1, 2 and all k are orthonormal (48 vectors).
"""

import math

from mhb.figlib import FULL, figure

N = 16
END = 4 * N


def w(n):
    return math.sin(math.pi * (n + 0.5) / (2 * N))


def phi(m, k):
    v = [0.0] * END
    for n in range(2 * N):
        v[m * N + n] = w(n) * math.sqrt(2 / N) * math.cos(math.pi / N * (n + 0.5 + N / 2) * (k + 0.5))
    return v


BASIS = [phi(m, k) for m in range(3) for k in range(N)]
for i, u in enumerate(BASIS):
    for j, v in enumerate(BASIS[:i + 1]):
        assert abs(sum(p * q for p, q in zip(u, v, strict=True)) - (i == j)) < 1e-12

ALT = ("Three rows over the axis from n = 0 to 63. Each row shows a vector as dots on stems between two thin arcs, the "
       "window and its negative. The top arc spans 0 to 31, the middle one 16 to 47, and the bottom one 32 to 63. The "
       "vectors make 2.5, 3.5 and 1.5 waves in 32 samples.")
SHOWN = ((0, 2), (1, 3), (2, 1))


@figure("c6-tfrq-mdct", size=(FULL * 0.9, 2.6), aspect="auto", alt=ALT)
def mdct(c):
    top = math.sqrt(2 / N)
    for row, (m, k) in enumerate(SHOWN):
        y = -0.85 * row
        c.segment((-0.5, y), (END - 0.5, y), color="muted", width=0.4)
        for s in (1, -1):
            c.function(lambda n, s=s, y=y, m=m: y + s * top * math.sin(math.pi * (n - m * N + 0.5) / (2 * N)),
                       m * N - 0.5, (m + 2) * N - 0.5, n=100, color="muted", width=0.5)
        for n, v in enumerate(phi(m, k)):
            if m * N <= n < (m + 2) * N:
                c.segment((n, y), (n, y + v), color="accent", width=0.8)
                c.point((n, y + v), color="accent", r=1.1)
        x = (m + 2) * N if row < 2 else m * N - 1
        c.label((x, y + 0.2), rf"\varphi_{{{m}, {k}}}", pos="right" if row < 2 else "left", size="footnotesize", gap=4)
    y = -0.85 * 2 - 0.5
    c.arrow((-0.5, y), (END + 2.5, y), color="ink", width=0.5)
    c.label((END + 2.5, y), "n", pos="right", size="footnotesize", gap=2)
    for n in (0, 16, 32, 48, 64):
        c.tick((n, y), (0, 1))
        c.label((n, y), str(n), pos="below", size="footnotesize", gap=2.6)
