"""S20, Chapter 11, fig:igs-bounce (04-igs-bounce.md).

Height against time for the ball of ex:igs-ball, with g = 9.8 m/s^2 and no air. The first fall from 2 m takes
t0 = sqrt(2 * 2 / g); bounce k rises to 2 * 0.75^k and takes 2 * sqrt(2 h_k / g). The first eight bounces are drawn
as arches. The asserts check that each arch is 3/4 as high and sqrt(3/4) times as long as the one before, and that
the total time t0 (1 + 2q/(1 - q)) is about 8.9 s and the total distance 14 m.
"""
import math

from mhb.figlib import FULL, figure

G = 9.8
t0 = math.sqrt(2 * 2 / G)
q = math.sqrt(0.75)
H = [2 * 0.75 ** k for k in range(1, 9)]
D = [2 * math.sqrt(2 * h / G) for h in H]
assert all(abs(H[k + 1] / H[k] - 0.75) < 1e-12 and abs(D[k + 1] / D[k] - q) < 1e-12 for k in range(7))
TOTAL = t0 * (1 + 2 * q / (1 - q))
assert abs(TOTAL - 8.898) < 0.01
assert abs(2 + 2 * 1.5 / (1 - 0.75) - 14) < 1e-12


@figure("s20-igs-bounce", size=(FULL * 0.9, 1.9), aspect="auto", alt="A graph of height in metres against time in seconds. The curve starts at 2 metres, falls to the ground, and then makes arches of heights 1.5, 1.125 and so on, each lower and shorter than the one before. A dashed vertical line at about 8.9 seconds marks the time when the bounces end.")
def bounce(c):
    c.axes(0, 9.5, 0, 2.1, xlabel="t \\text{ (s)}", ylabel="h \\text{ (m)}", xticks=[1, 2, 3, 4, 5, 6, 7, 8, 9],
           yticks=[0.5, 1, 1.5, 2], yticklabels=["0.5", "1", "1.5", "2"])
    pts = [(t0 * k / 30, 2 - G * (t0 * k / 30) ** 2 / 2) for k in range(31)]
    c.path(pts, color="accent", width=1.0)
    start = t0
    for h, d in zip(H, D):
        v = G * d / 2
        arch = [(start + d * k / 40, v * (d * k / 40) - G * (d * k / 40) ** 2 / 2) for k in range(41)]
        assert abs(max(y for _, y in arch) - h) < 1e-2
        c.path(arch, color="accent", width=1.0)
        start += d
    c.path([(TOTAL, 0), (TOTAL, 1.2)], color="muted", dash="dashed", width=0.8)
    c.label((TOTAL, 1.2), "8.9", pos="above", size="footnotesize")
