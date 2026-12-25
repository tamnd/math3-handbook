"""N11, Chapter 9, fig:edg-sequence. y_{j+1} = 2 * 2^j y_j^2 for y_0 = 0.24, 0.25 and 0.26."""

import math

from mhb.figlib import FULL, figure


def run(y, steps=8):
    out = [y]
    for j in range(steps):
        out.append(2 * 2 ** j * out[-1] ** 2)
    return out


for START in (0.24, 0.25, 0.26):
    for J, Y in enumerate(run(START)):
        assert abs(Y / (0.25 * 2.0 ** -J * (4 * START) ** (2 ** J)) - 1) < 1e-9
assert run(0.24)[8] < 1e-7 and run(0.26)[8] > 10

ALT = ("Three sequences that start together on a logarithmic axis. The middle one falls along a straight line. The "
       "lower one leaves the line after five steps and drops to 10^-8. The upper one falls at first, turns after "
       "five steps and goes up above 10.")


@figure("n11-edg-sequence", size=(FULL * 0.7, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 8.6, -8, 2, xlabel="j", ylabel="y_j", origin=(0, -8), xticks=[0, 2, 4, 6, 8],
           yticks=[-8, -6, -4, -2, 0, 2], yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1", "10^2"],
           over=0.3)
    for start, col, pos in ((0.24, "ink", "below left"), (0.25, "accent", "above"), (0.26, "ink", "above left")):
        pts = [(j, math.log10(y)) for j, y in enumerate(run(start))]
        c.path(pts, color=col, width=1)
        for q in pts:
            c.point(q, color=col, r=1.7)
        c.label(pts[7], f"{start}", pos=pos, size="footnotesize")
