"""S18, Chapter 3, fig:rexp-two-bases (01-rexp-order.md).

The points (k/4, b^(k/4)) for k = -8 to 8. (a) b = 2, rising. (b) b = 1/2, falling: the mirror image of (a) in the
y-axis, since (1/2)^r = 2^(-r).
"""
from mhb.figlib import FULL, figure

ks = range(-8, 9)
up = [(k / 4, 2 ** (k / 4)) for k in ks]
down = [(k / 4, 0.5 ** (k / 4)) for k in ks]
assert all(b[1] > a[1] for a, b in zip(up, up[1:])) and all(b[1] < a[1] for a, b in zip(down, down[1:]))
assert all(abs(d[1] - u[1]) < 1e-12 for u, d in zip(up, reversed(down)))
assert up[0] == (-2, 0.25) and up[-1] == (2, 4)


@figure("s18-rexp-two-bases", size=(FULL, 2.3), panels=2, aspect="auto", alt="Two panels of 17 dots each, at x = -2, -1.75, and so on up to 2. Left: the dots (x, 2 to the x) rise from height 0.25 to 4. Right: the dots (x, one half to the x) fall from height 4 to 0.25. The right panel is the mirror image of the left one.")
def two_bases(a, b):
    for c, pts, name in ((a, up, "b = 2"), (b, down, r"b = \tfrac{1}{2}")):
        c.axes(-2.2, 2.2, 0, 4.4, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4])
        c.points(pts, color="accent")
        c.point((0, 1), color="ink")
        c.caption = f"${name}$"
