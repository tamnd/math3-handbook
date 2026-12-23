"""S8, the milestone check: fig:s8-mile-sticks, fig:s8-mile-grid and fig:s8-mile-pie.

fig:s8-mile-sticks: a growing pattern of sticks: step n is a rectangle 2 squares high and n squares long, with
5n + 2 sticks: 7, 12 and 17 sticks in steps 1, 2 and 3.
fig:s8-mile-grid: the points A (1, 1), B (5, 1) and C (5, 4) on a grid from 0 to 6 across and 0 to 5 up.
fig:s8-mile-pie: the sports of 24 children: football 12, swimming 6, tennis 3 and running 3.

Method: the sticks are drawn one by one and counted, and check() tests the counts and the shares that the answers
quote. The helpers live in this program, as the milestone has no chapter kit.
"""
import math

from mhb.figlib import figure, style, tint
from mhb.figlib.school import kid


def check(what, got, want):
    if got != want:
        raise ValueError(f"{what}: got {got}, want {want}")


def stick(c, p, q):
    c.path([p, q], color="series2", width=2.8)


def sticks(c, n, at=(0, 0), s=0.5):
    """A rectangle 2 squares high and n squares long, made of sticks. Gives back the number of sticks."""
    x0, y0 = at
    count = 0
    for j in range(3):
        for i in range(n):
            stick(c, (x0 + i * s + 0.07, y0 + j * s), (x0 + (i + 1) * s - 0.07, y0 + j * s))
            count += 1
    for i in range(n + 1):
        for j in range(2):
            stick(c, (x0 + i * s, y0 + j * s + 0.07), (x0 + i * s, y0 + (j + 1) * s - 0.07))
            count += 1
    return count


ALT_MILE_STICKS = ("Three shapes made of sticks, side by side. (a) Step 1: 2 squares, one on top of the other. (b) "
                   "Step 2: 2 rows of 2 squares. (c) Step 3: 2 rows of 3 squares. Squares that touch share a stick.")


@figure("s8-mile-sticks", size=(2.9, 0.95), panels=3, ratios=(1, 1.4, 1.8), alt=ALT_MILE_STICKS)
def pattern(*cv):
    for k, c in enumerate(cv, start=1):
        kid(c, "normalsize")
        got = sticks(c, k)
        check("sticks", got, 5 * k + 2)
        c.caption = f"step {k}"


ALT_MILE_GRID = ("A grid numbered 0 to 6 across and 0 to 5 up, with three dots. A is 1 across and 1 up. B is 5 "
                 "across and 1 up. C is 5 across and 4 up.")


@figure("s8-mile-grid", size=(1.95, 1.7), alt=ALT_MILE_GRID)
def grid(c):
    kid(c, "normalsize")
    nx, ny = 6, 5
    for i in range(nx + 1):
        c.path([(i, 0), (i, ny)], color="light", width=style.GRID, layer=0)
    for j in range(ny + 1):
        c.path([(0, j), (nx, j)], color="light", width=style.GRID, layer=0)
    c.path([(0, 0), (nx + 0.5, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, 0), (0, ny + 0.5)], color="ink", width=style.AXIS, arrow="->")
    for i in range(1, nx + 1):
        c.label((i, 0), str(i), pos="below", size="footnotesize", gap=2.4)
    for j in range(1, ny + 1):
        c.label((0, j), str(j), pos="left", size="footnotesize", gap=2.4)
    c.label((0, 0), "0", pos="below left", size="footnotesize", gap=1.6)
    for p, name, pos in (((1, 1), "A", "above left"), ((5, 1), "B", "above right"), ((5, 4), "C", "above right")):
        c.point(p, r=2.4, color="series1")
        c.label(p, name, pos=pos, size="normalsize", color="series1", gap=2.4)


SPORTS = [("football", 12, "series1"), ("swimming", 6, "series2"), ("tennis", 3, "series3"),
          ("running", 3, "series4")]


ALT_MILE_PIE = ("A pie chart with four slices and no numbers. Football fills the right half. Swimming is the bottom "
                "left quarter. Tennis and running share the top left quarter, an eighth each.")


@figure("s8-mile-pie", size=(1.95, 1.5), alt=ALT_MILE_PIE)
def pie(c):
    kid(c, "normalsize")
    total = sum(n for _, n, _ in SPORTS)
    check("children", total, 24)
    check("swimming", SPORTS[1][1] * 4, total)
    r, a = 1.0, 90.0
    for word, n, col in SPORTS:
        b = a - 360 * n / total
        pts = [(0, 0)] + [(r * math.cos(math.radians(a + (b - a) * k / 40)),
                           r * math.sin(math.radians(a + (b - a) * k / 40))) for k in range(41)]
        c.polygon(pts, color="ink", width=0.6, fill=tint(col, 0.55))
        m = math.radians((a + b) / 2)
        if n >= 6:
            # the long word "swimming" turns 10 degrees away from the vertical edge, so it does not touch it
            mt, rt = (m - math.radians(10), 0.58) if word == "swimming" else (m, 0.55)
            c.label((rt * r * math.cos(mt), rt * r * math.sin(mt)), word, pos="center", size="footnotesize",
                    math=False)
        else:
            c.path([(0.8 * r * math.cos(m), 0.8 * r * math.sin(m)), (1.2 * r * math.cos(m), 1.2 * r * math.sin(m))],
                   color="ink", width=0.5)
            c.label((1.2 * r * math.cos(m), 1.2 * r * math.sin(m)), word, pos="left", size="footnotesize",
                    math=False, gap=1.0)
        a = b
    c.circle((0, 0), r, color="ink", width=0.9)
