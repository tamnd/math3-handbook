"""S20, Chapter 2, fig:ari-stairs (04-ari-middle.md).

A flight of stairs from one floor to the next, 315 cm higher, in 18 equal rises of 17.5 cm, with treads of
25 cm. The heights of the steps, 17.5, 35, 52.5, ..., 315, are an arithmetic sequence.
"""
from mhb.figlib import FULL, figure

H, N, T = 315, 18, 25
r = H / N
assert r == 17.5
prof = [(0.0, 0.0)]
for k in range(N):
    x, y = prof[-1]
    prof.append((x, y + r))
    if k < N - 1:
        prof.append((x + T, y + r))
prof.append((prof[-1][0] + 60, H))
assert abs(prof[-1][1] - H) < 1e-9 and prof[-2][0] == (N - 1) * T
U = 0.01


@figure("s20-ari-stairs", size=(FULL * 0.72, 2.4), alt="The side view of a flight of stairs with 18 equal steps from the floor up to the next floor, 315 cm higher. A brace marks the first step, 17.5 cm high. A brace on the right marks the total height, 315 cm.")
def stairs(c):
    pts = [(x * U, y * U) for x, y in prof]
    c.region(pts + [(pts[-1][0], 0)], color="accent", k=0.85, edge=None)
    c.path(pts, color="ink", width=1.0)
    c.segment((-0.6, 0), (pts[-1][0], 0), color="ink")
    c.brace((-0.04, 0), (-0.04, r * U))
    # the label of the short brace goes level with the top of the first step, clear of the floor line
    c.label((-0.04, r * U), r"17.5\text{ cm}", pos="left", gap=6, size="scriptsize")
    c.brace((pts[-1][0] + 0.1, H * U), (pts[-1][0] + 0.1, 0), r"315\text{ cm}", size="footnotesize")
    c.text((-0.6, 0), "floor", pos="below right", size="scriptsize")
