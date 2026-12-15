"""S10, Chapter 7, fig:prm-pairs. The divisors of 36 in a row, with an arc for each pair whose product is 36. In
each pair, one divisor is at most 6, and 6 x 6 = 36."""

from mhb.figlib import FULL, figure, tint

N = 36
STEP = 0.5


def arc(c, x0, x1, h):
    pts = []
    for k in range(25):
        t = k / 24
        x = x0 + (x1 - x0) * t
        pts.append((x, 0.25 + h * 4 * t * (1 - t)))
    c.path(pts, color="accent", width=0.7)


@figure("s10-prm-pairs", size=(FULL, 1.7), alt="The divisors of 36 in a row: 1, 2, 3, 4, 6, 9, 12, 18 and 36. Arcs join 1 with 36, 2 with 18, 3 with 12 and 4 with 9. The number 6 is in a shaded box, because 6 times 6 is 36. In each pair, the smaller number is on the left of 6.")
def pairs(c):
    divs = [d for d in range(1, N + 1) if N % d == 0]
    assert divs == [1, 2, 3, 4, 6, 9, 12, 18, 36]
    X = {d: k * STEP * 1.9 for k, d in enumerate(divs)}
    for d in divs:
        fill = tint("accent", 0.75) if d * d == N else "white"
        c.rounded_rect(X[d] - 0.25, -0.2, X[d] + 0.25, 0.2, r=0.06, color="muted", width=0.5, fill=fill)
        c.label((X[d], 0), str(d), pos="center", size="small")
    small = [d for d in divs if d * d < N]
    for k, d in enumerate(small):
        e = N // d
        assert d * e == N and d < 6 < e
        arc(c, X[d], X[e], 0.35 + 0.22 * (len(small) - k))
