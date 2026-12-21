"""N4, Chapter 3, fig:exu-picard-box. The box of the Picard-Lindelof theorem for y' = y^2, y(0) = 1.

With a = r = 1 the box is R = [-1, 1] x [0, 2], the bound is M = 4 and h = min(a, r/M) = 1/4. The program checks
that the solution y = 1/(1 - t) stays in the cone |y - 1| <= 4|t| for |t| <= 1/4, and that it leaves the box at
t = 1/2, where y = 2.
"""

from mhb.figlib import WIDE, figure, style

A, R = 1.0, 1.0
M = (1 + R) ** 2
H = min(A, R / M)
assert M == 4 and H == 0.25


def sol(t):
    return 1 / (1 - t)


assert all(abs(sol(t) - 1) <= M * abs(t) + 1e-12 for t in [k / 1000 * H for k in range(-1000, 1001)])
assert abs(sol(0.5) - 2) < 1e-15

ALT = ("A dashed square box from t = -1 to 1 and y = 0 to 2. Two dashed lines through (0, 1) with slopes 4 and -4 "
       "bound a shaded cone over the interval from -1/4 to 1/4. An increasing curve through (0, 1) stays in the cone "
       "and leaves the box through its top at t = 1/2.")
H_IN = 2.6


@figure("n4-exu-picard-box", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def picard_box(c):
    c.view(-1.45, 1.45, -0.35, 3.0)
    c.axes(-1.3, 1.3, 0, 2.7, xlabel="t", ylabel="y", xticks=[-1, -0.25, 0.25, 0.5, 1],
           xticklabels=["-1", r"-\tfrac14", r"\tfrac14", r"\tfrac12", "1"], yticks=[1, 2], halo=True)
    c.region([(0, 1), (H, 1 + M * H), (H, 1 - M * H)], color="accent")
    c.region([(0, 1), (-H, 1 + M * H), (-H, 1 - M * H)], color="accent")
    c.path([(-A, 0), (A, 0), (A, 2 * R), (-A, 2 * R)], closed=True, color="ink", width=style.CTRL, dash="dashed")
    for s in (1, -1):
        c.segment((-0.5, 1 - s * 2), (0.5, 1 + s * 2), color="muted", width=style.CTRL, dash="dashed")
    for t in (-H, H):
        c.segment((t, 0), (t, 2), color="light", width=style.GRID)
    n = 300
    c.curve([(-1.3 + (0.62 + 1.3) * i / n, sol(-1.3 + (0.62 + 1.3) * i / n)) for i in range(n + 1)])
    c.point((0, 1))
    c.point((0.5, 2), hollow=True)
    c.label((-A, 2 * R), "R", pos="above right", size="footnotesize")
