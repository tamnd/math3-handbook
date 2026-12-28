"""G14, Chapter 13, fig:chrn-projective-bundle. A ruled surface P over X = P^1 with a fibre F and the section sigma."""

from mhb.figlib import FULL, figure


def bend(t):
    """The height of the section over the point t of the base."""
    return 0.75 + 1.8 * t * (1 - t)


FIBRES = [0.12, 0.27, 0.42, 0.72, 0.87]
F = 0.57
W, H = 6.4, 2.2
assert all(0 < bend(t) < H for t in FIBRES + [F])          # each fibre meets the section in one point of the surface

ALT = ("A rectangle P stands for a ruled surface over a line X, which is drawn below it. Vertical segments are the fibres. "
       "One of them is marked F. The curve sigma goes from left to right and meets each fibre once.")


@figure("g14-chrn-projective-bundle", size=(FULL, 2.2), alt=ALT)
def ruled(c):
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=0.8)
    for t in FIBRES:
        c.segment((W * t, 0), (W * t, H), color="muted", width=0.7)
        c.point((W * t, bend(t)), r=1.5)
    c.segment((W * F, 0), (W * F, H), color="series2", width=1.6)
    c.curve([(W * k / 80, bend(k / 80)) for k in range(81)], color="series1", width=1.6)
    c.point((W * F, bend(F)), r=2.2)
    c.label((W * F, H), "F", pos="above", color="series2")
    c.label((W, bend(1)), r"\sigma", pos="right", color="series1")
    c.label((0, H), "P", pos="left")
    c.segment((0, -1.2), (W, -1.2), color="ink", width=1.4)
    c.label((W, -1.2), r"X = \mathbb{P}^1", pos="right")
    c.point((W * F, -1.2), color="series2", r=2.2)
    c.arrow((W * 0.2, -0.2), (W * 0.2, -1.0), width=0.9)
    c.label((W * 0.2, -0.6), "p", pos="left", size="small")
