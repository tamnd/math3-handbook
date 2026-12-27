"""N24, Chapter 6, fig:plem-triangle. The two orders of integration near the point (t, t).

The axes are tau and tau_1, measured from t. Left: a line with a fixed tau and a gap where tau_1 = tau. Right: a line with a
fixed tau_1 and gaps where tau = t and where tau = tau_1. The program checks that the gaps lie on the singular lines.
"""

from mhb.figlib import FULL, figure

EPS = 0.16
FIXED = 0.75


def pieces(gaps, a=-1.2, b=1.35):
    """The intervals of [a, b] outside the gaps [g - EPS, g + EPS]."""
    out = []
    for g in sorted(gaps):
        out.append((a, g - EPS))
        a = g + EPS
    return out + [(a, b)]


LEFT, RIGHT = pieces([FIXED]), pieces([0, FIXED])
assert all(not (lo < FIXED < hi) for lo, hi in LEFT + RIGHT) and all(not (lo < 0 < hi) for lo, hi in RIGHT)
assert len(LEFT) == 2 and len(RIGHT) == 3 and all(lo < hi for lo, hi in LEFT + RIGHT)

ALT = ("Two pictures of a square around the point (t, t), each with the vertical line tau = t and the diagonal tau_1 = tau. "
       "In the left one a thick vertical line is interrupted where it meets the diagonal. In the right one a thick "
       "horizontal line is interrupted at two places, at the line tau = t and at the diagonal.")


@figure("n24-plem-triangle", size=(FULL * 0.95, 2.3), panels=2, alt=ALT)
def triangle(left, right):
    for c in (left, right):
        c.view(-1.65, 1.95, -1.55, 1.6)
        c.polygon([(-1.2, -1.2), (1.35, -1.2), (1.35, 1.35), (-1.2, 1.35)], color="light", width=0.6)
        c.segment((-1.2, -1.2), (1.35, 1.35), color="muted", width=0.9)
        c.segment((0, -1.2), (0, 1.35), color="muted", width=0.9, dash="dashed")
        c.point((0, 0), color="ink", r=1.8)
        c.label((0, -1.2), r"\tau = t", pos="below", size="footnotesize", color="muted", gap=4)
        c.label((1.35, 1.35), r"\tau_1 = \tau", pos="right", size="footnotesize", color="muted", gap=3)
        c.label((0, 0), "(t, t)", pos="below right", size="footnotesize", gap=3)
    for lo, hi in LEFT:
        left.segment((FIXED, lo), (FIXED, hi), color="series1", width=1.6)
    for lo, hi in RIGHT:
        right.segment((lo, FIXED), (hi, FIXED), color="series2", width=1.6)
    left.caption = r"first over $\tau_1$"
    right.caption = r"first over $\tau$"
