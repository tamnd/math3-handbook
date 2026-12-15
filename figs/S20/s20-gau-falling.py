"""S20, Chapter 3, fig:gau-falling (04-gau-odd.md).

A stone falls from rest with s(t) = 4.9 t^2 metres (no air). Its places at t = 0..4 s are dots on a vertical line,
drawn downwards at 1 unit for 10 m. On the left the distance from the start, 4.9 * t^2; on the right the distance
of each second, 4.9 * (2t - 1).
"""
from mhb.figlib import FULL, figure

s = [round(4.9 * t * t, 1) for t in range(5)]
gaps = [round(s[t] - s[t - 1], 1) for t in range(1, 5)]
assert s == [0, 4.9, 19.6, 44.1, 78.4] and gaps == [4.9, 14.7, 24.5, 34.3]
assert all(abs(g - 4.9 * (2 * t - 1)) < 1e-9 for t, g in enumerate(gaps, start=1))


def Y(d):
    return -d / 10


@figure("s20-gau-falling", size=(FULL * 0.85, 2.6), alt="A vertical line going down from the start. Dots mark the stone at 0, 1, 2, 3 and 4 seconds. On the left are the distances from the start: 0, 4.9, 19.6, 44.1 and 78.4 metres. On the right, braces show the distances of the single seconds: 4.9, 14.7, 24.5 and 34.3 metres, which are 4.9 metres times 1, 3, 5 and 7.")
def falling(c):
    c.segment((0, 0.3), (0, Y(82)), color="muted")
    for t, d in enumerate(s):
        c.point((0, Y(d)), color="accent", r=2.6)
        c.text((-0.25, Y(d)), f"{t} s: {d:g} m".replace(".", "."), pos="left", size="footnotesize")
    for t in range(1, 5):
        c.brace((0.35, Y(s[t - 1])), (0.35, Y(s[t])), f"{gaps[t - 1]:g}\\text{{ m}} = 4.9 \\cdot {2 * t - 1}",
                size="footnotesize")
