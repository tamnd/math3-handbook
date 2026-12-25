"""N1, Chapter 11, fig:ftc-log-product. The area under 1/t from a to ab equals the area from 1 to b.

Panel (a) shades the region under 1/t from 1 to b = 2. Panel (b) shades the region from a = 1.5 to ab = 3. The
stretch t = a s maps [1, b] onto [a, ab]: it multiplies the widths by a and divides the heights by a, so the
rectangles of a lower or an upper sum keep their areas. The program checks with fractions that the lower and the
upper sums with 8 equal pieces are the same for both intervals, and draws the rectangles of the lower sums.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style

A, B, N = 1.5, 2.0, 8


def lower(a, b, n):
    w = (b - a) / n
    return [(a + (k - 1) * w, a + k * w) for k in range(1, n + 1)]


def lsum(a, b, n):
    return sum((q - p) / q for p, q in lower(a, b, n))


def usum(a, b, n):
    return sum((q - p) / p for p, q in lower(a, b, n))


a, b = Fr(3, 2), Fr(2)
assert lsum(Fr(1), b, N) == lsum(a, a * b, N) and usum(Fr(1), b, N) == usum(a, a * b, N)


def panel(c, x0, x1, ticks, labels):
    c.axes(0, 3.4, 0, 1.25, xlabel="t", ylabel="y", xticks=ticks, xticklabels=labels, yticks=[1])
    ts = [x0 + (x1 - x0) * i / 60 for i in range(61)]
    c.region([(x0, 0)] + [(t, 1 / t) for t in ts] + [(x1, 0)], color="grey", k=0.75)
    for p, q in lower(x0, x1, N):
        c.region([(p, 0), (q, 0), (q, 1 / q), (p, 1 / q)], k=0.65, edge="ink", width=style.CONSTR * 0.6)
    c.function(lambda t: 1 / t, 0.85, 3.3)


@figure("n1-log-product", size=(FULL, 1.9), panels=2, aspect="auto", alt="Two copies of the hyperbola y = 1 over t. Left: the region from 1 to b = 2 with eight lower rectangles. Right: the region from a = 1.5 to ab = 3 with eight lower rectangles that are wider and lower; the two regions have the same area.")
def log_product(p, q):
    panel(p, 1.0, B, [1, B], [r"$1$", r"$b$"])
    p.caption = r"from $1$ to $b$"
    panel(q, A, A * B, [1, A, A * B], [r"$1$", r"$a$", r"$ab$"])
    q.caption = r"from $a$ to $ab$"
