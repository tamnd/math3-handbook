"""S17, Chapter 7, fig:pdiv-graphs (02-pdiv-theorem.md).

(a) y = p(x) = x^3 - 2x^2 - 5x + 6 and y = (x - 2)(x^2 - 5): the first graph is the second moved down by 4,
the remainder. (b) y = 2x^3 - 3x^2 + 4 and y = (x^2 + 1)(2x - 3): the gap is 7 - 2x, a polynomial of degree 1,
less than the degree 2 of the divisor.
"""
from mhb.figlib import FULL, figure


def halo_ticks(c, n0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

p = lambda x: x**3 - 2 * x**2 - 5 * x + 6
dq = lambda x: (x - 2) * (x * x - 5)
u = lambda x: 2 * x**3 - 3 * x**2 + 4
ev = lambda x: (x * x + 1) * (2 * x - 3)
for x in range(-5, 6):
    assert dq(x) - p(x) == 4 and u(x) - ev(x) == 7 - 2 * x


@figure("s17-pdiv-graphs", size=(FULL, 2.8), panels=2, aspect="auto", share=False, alt="Two panels. On the left, two cubic graphs of the same shape, one exactly 4 units below the other; short vertical marks of length 4 join them. On the right, two cubic graphs whose vertical gap changes along the x-axis: it is 7 minus 2x, and four marks show the lengths 8, 6, 4 and 3 from left to right.")
def graphs(a, b):
    a.axes(-3, 4, -10, 10, xticks=[-2, -1, 1, 2, 3], yticks=[-8, -4, 4, 8], grid=True)
    halo_ticks(a, 0)
    a.function(dq, -2.9, 4, color="series1", ymax=10)
    a.function(p, -2.9, 4, color="series2", ymax=10)
    for x in (-1.5, 0.5, 2.5):
        a.segment((x, p(x)), (x, dq(x)), color="ink", width=0.7)
    a.label((0.5, 4.0), "4", pos="right", size="footnotesize")
    a.label((0.3, -6.2), "(x - 2)(x^2 - 5)", pos="right", size="footnotesize", color="series1")
    a.label((0.3, -8.4), "p(x)", pos="right", size="footnotesize", color="series2")
    a.caption = "the gap is $4$"
    b.axes(-2, 3, -12, 12, xticks=[-1, 1, 2], yticks=[-8, -4, 4, 8], grid=True)
    halo_ticks(b, 0)
    b.function(ev, -1.9, 3, color="series1", ymax=12)
    b.function(u, -1.9, 3, color="series2", ymax=12)
    for x in (-0.5, 0.5, 1.5, 2.0):
        b.segment((x, u(x)), (x, ev(x)), color="ink", width=0.7)
        b.label((x, (u(x) + ev(x)) / 2), f"{7 - 2 * x:g}", pos="left" if x == 1.5 else "right", size="footnotesize",
                halo=x == 2.0)
    b.label((0.3, -7.0), "2x^3 - 3x^2 + 4", pos="right", size="footnotesize", color="series2")
    b.label((0.3, -9.6), "(x^2 + 1)(2x - 3)", pos="right", size="footnotesize", color="series1")
    b.caption = "the gap is $7 - 2x$"
