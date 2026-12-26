"""F9, Chapter 8, fig:east-opening. The values 2^aleph_n for n <= 5 in three models of Easton's theorem."""

from mhb.figlib import FULL, figure

N = range(6)
OMEGA1 = 100                                        # stands for the index omega + 1


def value(plan, n):
    """The least regular index above n that is at least each planned index at or below n (all indices are regular)."""
    return max([n + 1] + [v for k, v in plan.items() if k <= n])


GCH = [value({}, n) for n in N]
TWO = [value({0: 3, 1: 5}, n) for n in N]
FLAT = [value({0: OMEGA1}, n) for n in N]
assert GCH == [1, 2, 3, 4, 5, 6] and TWO == [3, 5, 5, 5, 5, 6] and set(FLAT) == {OMEGA1}

ALT = ("A diagram with n from 0 to 5 on the horizontal axis and the cardinals aleph_1 to aleph_6 and, above a gap, "
       "aleph_(omega+1) on the vertical axis. Circles on a full line have the heights 1, 2, 3, 4, 5, 6. Squares on a "
       "dashed line have the heights 3, 5, 5, 5, 5, 6, so they meet the circles at n = 4 and n = 5. Triangles on a "
       "dotted line are all in the top row, at aleph_(omega+1).")
DX, DY, TOP = 1.45, 0.6, 7.7


def at(n, v):
    return n * DX, DY * (TOP if v == OMEGA1 else v)


@figure("f9-east-opening", size=(FULL * 0.92, 2.9), alt=ALT)
def opening(c):
    right = 5 * DX + 0.5
    for v in [*range(1, 7), OMEGA1]:
        y = at(0, v)[1]
        c.segment((-0.5, y), (right, y), color="light", width=0.4)
        c.label((-0.5, y), r"\aleph_{\omega + 1}" if v == OMEGA1 else rf"\aleph_{v}", pos="left", size="footnotesize",
                gap=4)
    y0 = 0.45 * DY
    c.segment((-0.5, y0), (right, y0), width=0.5)
    c.segment((-0.5, y0), (-0.5, 6.35 * DY), width=0.5)
    c.segment((-0.5, 7.25 * DY), (-0.5, (TOP + 0.4) * DY), width=0.5)
    for k in (6.55, 6.8, 7.05):
        c.point((-0.5, k * DY), r=0.6)
    for n in N:
        c.tick((n * DX, y0))
        c.label((n * DX, y0), rf"2^{{\aleph_{n}}}", pos="below", size="footnotesize", gap=4)
    c.polyline([at(n, v) for n, v in enumerate(TWO)], color="accent", width=1.0, dash="dashed")
    c.polyline([at(n, v) for n, v in enumerate(GCH)], color="ink", width=1.0)
    c.polyline([at(n, v) for n, v in enumerate(FLAT)], color="muted", width=1.0, dash="dotted")
    s = 0.13
    for n in N:
        x, y = at(n, TWO[n])
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], color="accent", width=1.0,
                  fill="white")
        c.point(at(n, GCH[n]), r=2.2)
        x, y = at(n, FLAT[n])
        c.polygon([(x - s, y - 0.8 * s), (x + s, y - 0.8 * s), (x, y + 1.1 * s)], color="muted", width=1.0, fill="white")
