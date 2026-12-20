"""S18, Chapter 8, fig:logl-slide (05-logl-tables.md).

A slide rule. The D scale (fixed, below) has the mark x at 10 log x. The C scale (above) is moved right by
10 log 2, so its mark y is at 10 log 2 + 10 log y = 10 log 2y. A cursor at 10 log 7 joins C 3.5 and D 7.
"""
import math

from mhb.figlib import FULL, figure, tint

X = lambda v: 10 * math.log10(v)
S = X(2)
assert all(abs(S + X(y) - X(2 * y)) < 1e-12 for y in (2, 3, 3.5, 4.5))
assert abs(S + X(3.5) - X(7)) < 1e-12
MINOR = [1 + k / 10 for k in range(1, 10)] + [2 + k / 2 for k in range(1, 16) if k % 2]


def scale(c, shift, d, halo_at=()):
    """The marks 1..10 of a scale that starts at the edge y = 0 and grows in the direction d (+1 up, -1 down)."""
    for v in range(1, 11):
        c.segment((shift + X(v), 0), (shift + X(v), 0.4 * d), width=0.6)
        c.label((shift + X(v), 0.4 * d), str(v), pos="above" if d > 0 else "below", size="scriptsize", gap=0.8,
                halo=v in halo_at)
    for v in MINOR:
        c.segment((shift + X(v), 0), (shift + X(v), 0.2 * d), width=0.4)


@figure("s18-logl-slide", size=(FULL, 1.6), aspect="auto", alt="Two logarithmic scales, one above the other. The upper scale C is moved to the right so that its 1 is above the 2 of the lower scale D. A vertical cursor line passes through 3.5 on the C scale and 7 on the D scale.")
def fig(c):
    c.polygon([(-0.3, -1.0), (10.3, -1.0), (10.3, 0), (-0.3, 0)], color="muted", width=0.5)
    c.polygon([(S - 0.3, 0), (S + 10.3, 0), (S + 10.3, 1.0), (S - 0.3, 1.0)], color="muted", width=0.5,
              fill=tint("ink", 0.96))
    # the cursor at 7 and the dashed line at 2 run through these numbers, so they get a halo
    scale(c, S, 1, halo_at=(1,))
    scale(c, 0, -1, halo_at=(2, 7))
    c.label((X(7), 0.25), "3.5", pos="right", size="scriptsize", color="accent", math=False)
    c.text((S + 10.6, 0.5), "C", pos="right", size="footnotesize")
    c.text((10.6, -0.5), "D", pos="right", size="footnotesize")
    c.segment((X(7), -1.3), (X(7), 1.3), color="accent", width=1.0)
    c.segment((S, -1.15), (S, 1.15), color="muted", dash="dashed", width=0.6)
