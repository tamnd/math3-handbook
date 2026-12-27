"""S10, Chapter 1, fig:bz-line-build. The number line made symmetric in three steps: (a) the line of the earlier
books, from 0 to the right; (b) its mirror image in 0, each mark n of the right half copied to the left as -n;
(c) the whole line from -6 to 6."""

from mhb.figlib import FULL, figure
from _s10 import signed_line

U = 0.42
N = 6


@figure("s10-bz-line-build", size=(FULL, 2.2), alt="Three number lines. The first starts at 0 and goes right to 6. The second copies the marks 1, 2 and 3 to the left of 0 as -1, -2 and -3, with arrows. The third goes from -6 to 6.")
def build(c):
    # (a) the half line, y = 0
    X = signed_line(c, 0, N, unit=U, y=0, over=0, arrows=None, shade=False)
    c.path([(X(0), 0), (X(N) + 0.35, 0)], color="ink", width=0.7, arrow="->")
    c.text((X(-6) - 0.3, 0), "(a)", pos="left", size="small")
    # (b) mirror: the marks 1..3 copied to the left
    y = -1.25
    signed_line(c, 0, N, unit=U, y=y, over=0, arrows=None, shade=False)
    c.path([(X(0), y), (X(N) + 0.35, y)], color="ink", width=0.7, arrow="->")
    for k in range(1, N + 1):
        c.tick((X(-k), y), (0, 1), length=3.5)
        if k <= 3:
            c.label((X(-k), y), f"-{k}", pos="below", size="footnotesize", gap=3.2)
            h = 0.22 + 0.12 * k
            pts = [(X(k) + (X(-k) - X(k)) * t, y + 0.1 + 4 * h * t * (1 - t)) for t in [i / 40 for i in range(41)]]
            c.path(pts, color="accent", width=0.8, arrow="->", dash="dashed")
    c.path([(X(-N) - 0.35, y), (X(0), y)], color="ink", width=0.7, dash="dashed")
    c.text((X(-6) - 0.3, y), "(b)", pos="left", size="small")
    # (c) the whole line
    y = -2.25
    signed_line(c, -N, N, unit=U, y=y)
    c.text((X(-6) - 0.3, y), "(c)", pos="left", size="small")
