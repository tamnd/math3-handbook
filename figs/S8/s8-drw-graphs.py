"""S8, Chapter 6, fig:drw-opening, fig:drw-plot, fig:drw-stairs and fig:drw-curve.

fig:drw-opening: (a) rows of 1, 2 and 3 squares of sticks with their counts; (b) the points (n, 3n + 1) for n = 1 to 5
on a grid with a step of 2 going up, and a ruler along them.
fig:drw-plot: the table of 3n + 1 for 1 to 5, with the column 3 | 10 tinted and an arrow to its point (3, 10).
fig:drw-stairs: the points of 3n + 1 with a stair of 1 across and 3 up between each two.
fig:drw-curve: the points of 3n + 1 (dots, on a line) and of n x n (rings, on a bending curve) for n = 1 to 5.

Method: the points come from the rules; the sticks are counted and checked against 3n + 1.
"""
import math

from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s8kit_drw import Chart, check, sticks


def rule(n):
    return 3 * n + 1


PTS = [(n, rule(n)) for n in range(1, 6)]


ALT_DRW_OPENING = ("(a) Rows of squares made of sticks, labelled 1 square: 4 sticks, 2 squares: 7 sticks, 3 "
                   "squares: 10 sticks. (b) A grid with squares 0 to 5 across and sticks 0 to 18 up, in steps of 2. "
                   "Five dots stand at 4, 7, 10, 13 and 16 above 1 to 5, and a ruler lies along them.")


@figure("s8-drw-opening", size=(FULL, 2.6), panels=2, ratios=(1, 1.25), alt=ALT_DRW_OPENING)
def opening(a, b):
    kid(a)
    for k, n in enumerate((1, 2, 3)):
        y = -k * 1.1
        got = sticks(a, n, at=(0, y), s=0.6)
        check(f"sticks of {n}", got, rule(n))
        a.text((2.0, y + 0.3), f"{n} square" + ("s" if n > 1 else "") + f": {got} sticks", pos="right",
               size="footnotesize")
    a.caption = "rows of squares"
    kid(b)
    ch = Chart(b, 5, 18, ystep=2, ux=0.7, uy=0.32, xname="squares", yname="sticks")
    # the ruler: a long strip just under the line through the points
    p, q = ch.P(0.3, rule(0.3)), ch.P(5.6, rule(5.6))
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    nx, ny = dy / L, -dx / L
    off, w = 0.08, 0.32
    pts = [(p[0] + off * nx, p[1] + off * ny), (q[0] + off * nx, q[1] + off * ny),
           (q[0] + (off + w) * nx, q[1] + (off + w) * ny), (p[0] + (off + w) * nx, p[1] + (off + w) * ny)]
    b.polygon(pts, color="ink", width=0.5, fill=tint("muted", 0.85), layer=1)
    for k in range(1, 18):
        t = k / 18
        bx, by = p[0] + t * dx + off * nx, p[1] + t * dy + off * ny
        m = 0.1 if k % 2 else 0.16
        b.segment((bx, by), (bx + m * nx, by + m * ny), color="ink", width=0.35)
    ch.dots(PTS)
    b.caption = "the points of the table"


ALT_DRW_PLOT = ("Left: a table with squares 1 to 5 and sticks 4, 7, 10, 13 and 16; the column 3 and 10 is tinted. "
                "An arrow goes from it to a grid on the right, squares across and sticks up. There the point (3, "
                "10) is large, with dashed lines down to 3 and across to 10. Four small dots show the other "
                "columns.")


@figure("s8-drw-plot", size=(FULL, 2.6), alt=ALT_DRW_PLOT)
def plot(c):
    kid(c)
    # the table, upper left
    x0, y0, head, w, h = -5.2, 2.6, 1.35, 0.6, 0.55
    rows = [["squares"] + [str(n) for n, _ in PTS], ["sticks"] + [str(v) for _, v in PTS]]
    for i, row in enumerate(rows):
        y = y0 - i * h
        c.polygon([(x0, y), (x0 + head, y), (x0 + head, y - h), (x0, y - h)], color="ink", width=0.5,
                  fill=tint("accent", 0.85))
        c.text((x0 + head / 2, y - h / 2), row[0], size="footnotesize")
        for j, v in enumerate(row[1:]):
            x = x0 + head + j * w
            fill = tint("accent", 0.7) if j == 2 else "white"
            c.polygon([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], color="ink", width=0.5, fill=fill)
            c.label((x + w / 2, y - h / 2), v, pos="center", size="normalsize")
    ch = Chart(c, 5, 16, ystep=2, ux=0.7, uy=0.32, xname="squares", yname="sticks")
    ch.dots([p for p in PTS if p[0] != 3], color="ink", r=1.8)
    ch.dots([(3, 10)], r=2.6)
    ch.guide(3, 10, dash="dashed")
    c.label(ch.P(3, 10), "(3, 10)", pos="above left", size="normalsize", color="accent", gap=3)
    cx = x0 + head + 2.5 * w
    c.arrow((cx, y0 - 2 * h - 0.05), (ch.P(3, 10)[0] - 0.25, ch.P(3, 10)[1] - 0.05), color="accent", width=0.8)


ALT_DRW_STAIRS = ("A grid with input 0 to 5 across and output 0 to 16 up. Six dots at (0, 1), (1, 4), (2, 7), (3, "
                  "10), (4, 13) and (5, 16) lie on a dashed straight line. A staircase goes from dot to dot: each "
                  "stair is 1 across and then 3 up, and each rise is labelled 3.")


@figure("s8-drw-stairs", size=(3.8, 2.9), alt=ALT_DRW_STAIRS)
def stairs(c):
    kid(c)
    ch = Chart(c, 5, 16, ystep=2, ux=0.75, uy=0.3, xname="input", yname="output")
    pts = [(n, rule(n)) for n in range(0, 6)]
    ch.rule(rule, 0, 5, color="muted", width=0.6, dash="dashed")
    for p, q in zip(pts, pts[1:]):
        check("stair", q[1] - p[1], 3)
        ch.stair(p, q, label="3")
    ch.dots(pts)


ALT_DRW_CURVE = ("A grid with input 0 to 5 across and output 0 to 25 up. Filled dots for 3n + 1, from (0, 1) to (5, "
                 "16), lie on a solid straight line. Rings for n times n, at (1, 1), (2, 4), (3, 9), (4, 16) and "
                 "(5, 25), lie on a dashed curve that bends up and crosses the line between 3 and 4.")


@figure("s8-drw-curve", size=(3.8, 3.0), alt=ALT_DRW_CURVE)
def curve(c):
    kid(c)
    ch = Chart(c, 5, 25, ystep=5, ux=0.75, uy=0.5, xname="input", yname="output")
    ch.rule(rule, 0, 5, color="accent", width=0.9)
    ch.rule(lambda x: x * x, 0, 5, color="ink", width=0.7, dash="dashed")
    ch.dots([(n, rule(n)) for n in range(0, 6)])
    sq = [(n, n * n) for n in range(1, 6)]
    check("square steps", [q[1] - p[1] for p, q in zip(sq, sq[1:])], [3, 5, 7, 9])
    ch.rings(sq)
    c.label(ch.P(5, 16), "3n + 1", pos="right", size="normalsize", color="accent", gap=4)
    c.label(ch.P(5, 25), r"n \times n", pos="right", size="normalsize", gap=4)
