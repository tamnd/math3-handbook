"""N13, Chapter 5, fig:hlp-pieces. A function of period 1 with a corner and a jump, and five of its pieces.

f(x) = 1 - 2 |x - 1/4| + (x - 1/4) for -1/4 <= x < 3/4. The slope falls from 3 to -1 at 1/4, and f falls from 1/2 to -1/2 at
3/4. The program finds the pieces with the fast Fourier transform of 2^14 samples. It checks that the sup of the piece near
the jump stays at 0.4149/2 = 0.2074 and that the sup near the corner halves from one j to the next.
"""

import numpy as np

from mhb.figlib import FULL, figure

n = 2 ** 14


def eta(s):
    return np.where(s > 0, np.exp(-1 / np.where(s > 0, s, 1)), 0.0)


def phi(x):
    x = np.abs(x)
    return eta(2 - x) / (eta(2 - x) + eta(x - 1))


X = np.arange(n) / n
Y = np.where(X < 0.75, X, X - 1) - 0.25
F = 1 - 2 * np.abs(Y) + Y
F[3 * n // 4] = 0
K = np.abs(np.fft.fftfreq(n, 1 / n))
C = np.fft.fft(F)
D = {j: np.real(np.fft.ifft(C * (phi(K / 2 ** j) - phi(2 * K / 2 ** j)))) for j in range(2, 8)}
JUMP = {j: np.max(np.abs(D[j][n // 2 + n // 8:])) for j in D}
CORNER = {j: np.max(np.abs(D[j][3 * n // 16: 5 * n // 16])) for j in D}
assert all(abs(JUMP[j] - 0.2074) < 5e-3 for j in range(3, 8)) and all(0.205 < JUMP[j] < 0.22 for j in range(2, 7))
assert all(abs(CORNER[j + 1] / CORNER[j] - 0.5) < 0.05 for j in range(4, 7))
print("jump", JUMP, "corner", CORNER)

ALT = ("Left: a graph over [0, 1] that rises to a corner of the height 1 at 1/4, falls with a gentle slope to 1/2 at 3/4, "
       "jumps down to -1/2 there and rises again. Right: five wavy curves, one below the other. Each has a wave at 3/4 "
       "of the same height, which becomes thinner from line to line, and a wave at 1/4, which soon is too small to see.")


@figure("n13-hlp-pieces", size=(FULL * 0.95, 2.8), panels=2, share=False, aspect="auto", alt=ALT)
def pieces(left, right):
    left.axes(0, 1.1, -0.6, 1, xlabel="x", ylabel="", xticks=[0.25, 0.75, 1], xticklabels=[r"\frac14", r"\frac34", "1"],
              yticks=[-0.5, 0.5, 1], zero="", over=0.05)
    left.path([(0, 0.25), (0.25, 1), (0.75, 0.5)], color="accent", width=1.3)
    left.path([(0.75, -0.5), (1, 0.25)], color="accent", width=1.3)
    for a, b in ((0.5, 0.03), (-0.2, -0.5)):
        left.path([(0.75, a), (0.75, b)], color="muted", width=0.6, dash="dashed")
    left.caption = "$f$"
    for j in range(2, 7):
        y = float(6 - j)
        right.path([(0, y), (1, y)], color="light", width=0.5)
        right.path([(i / 2048, y + 2 * float(D[j][i * (n // 2048) % n])) for i in range(2049)], color="accent", width=1.0)
        right.label((0, y), f"j = {j}", pos="left", size="scriptsize", gap=4)
    for x, t in ((0, "0"), (0.25, r"\frac14"), (0.75, r"\frac34"), (1, "1")):
        right.path([(x, -0.7), (x, -0.63)], color="ink", width=0.6)
        right.label((x, -0.7), t, pos="below", size="footnotesize", gap=2)
    right.path([(0, -0.7), (1, -0.7)], color="ink", width=0.6)
    right.caption = r"$\Delta_j f$"
