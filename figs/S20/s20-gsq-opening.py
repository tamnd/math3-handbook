"""S20, Chapter 4, fig:gsq-opening (index.md).

The ball of the opening question. It falls from 2 m and rises after each bounce to 3/4 of the height before:
1.5, 1.125, 0.84375 and 0.6328 m. Each flight is a parabola; its width is proportional to the square root of its
height, as for a ball thrown up and caught at the same level. The peaks carry their heights.
"""
from mhb.figlib import FULL, figure

H = [2 * 0.75 ** k for k in range(5)]
assert abs(H[1] - 1.5) < 1e-12 and abs(H[2] - 1.125) < 1e-12 and abs(H[4] - 0.6328125) < 1e-12
assert all(abs(b / a - 0.75) < 1e-12 for a, b in zip(H, H[1:]))
W = 1.6                       # the half width of a flight of height 1
x, flights = 0.0, []
for h in H[1:]:
    w = W * h ** 0.5
    flights.append((x, x + 2 * w, h))
    x += 2 * w


@figure("s20-gsq-opening", size=(FULL, 2.0), aspect="auto", alt="A ball drops from a height of 2 m onto the ground at the left. It bounces four times, in arcs that get lower to the right. The tops of the arcs are marked 1.5, 1.125, 0.84 and 0.63 m. A dashed line at the left marks the start at 2 m.")
def opening(c):
    c.path([(-0.6, 0), (x + 0.5, 0)], color="ink", width=0.8)
    c.path([(0, 2), (0, 0)], color="accent", dash="dashed", arrow="->")
    c.point((0, 2), color="accent", r=3.2)
    c.label((0, 2), "2 \\text{ m}", pos="right", size="footnotesize")
    for x0, x1, h in flights:
        m = (x0 + x1) / 2
        c.function(lambda t, x0=x0, x1=x1, h=h: h * 4 * (t - x0) * (x1 - t) / (x1 - x0) ** 2, x0, x1,
                   color="accent", width=1.0)
        c.segment((m, 0), (m, h), color="muted", dash="dotted", width=0.5)
        c.label((m, h), (f"{h:g}" if h > 1 else f"{h:.2f}") + " \\text{ m}", pos="above", size="footnotesize")
    c.text((x + 0.3, -0.12), "ground", pos="below left", size="footnotesize", color="muted")
