"""S10, Chapter 5, fig:imu-running. The product (-2) x 3 x (-1) x (-4) from left to right. Each negative factor
changes the sign of the product so far, and each positive factor keeps it. Three negative factors make the
product negative: -24."""

from mhb.figlib import FULL, figure, tint

FACTORS = [-2, 3, -1, -4]
DX = 1.15


def box(c, x, y, text, shade):
    c.rounded_rect(x - 0.38, y - 0.2, x + 0.38, y + 0.2, r=0.06, color="ink", width=0.6,
                   fill=tint("accent", 0.75) if shade else "white")
    c.label((x, y), text, size="small", pos="center")


@figure("s10-imu-running", size=(FULL, 1.7), alt="A top row of four boxes with the factors -2, 3, -1 and -4. Under each, a box with the product so far: -2, -6, 6 and -24. Arrows go from each product to the next. The boxes with negative numbers are shaded.")
def running(c):
    x0 = 1.3
    c.text((x0 - 0.6, 0), "factor", pos="left", size="footnotesize")
    c.text((x0 - 0.6, -1.0), "product so far", pos="left", size="footnotesize")
    p = 1
    for k, f in enumerate(FACTORS):
        x = x0 + k * DX
        box(c, x, 0, str(f), f < 0)
        p *= f
        box(c, x, -1.0, str(p), p < 0)
        c.path([(x, -0.22), (x, -0.78)], color="muted", width=0.6, arrow="->")
        if k > 0:
            c.path([(x - DX + 0.42, -1.0), (x - 0.42, -1.0)], color="muted", width=0.6, arrow="->")
    assert p == -24 and sum(f < 0 for f in FACTORS) % 2 == 1
