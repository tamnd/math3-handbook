"""S17, Chapter 8, fig:rft-lagrange (05-rft-interpolate.md).

Nodes 0, 1, 2. (a) The three polynomials L0 = (x - 1)(x - 2)/2, L1 = -x(x - 2), L2 = x(x - 1)/2: each is 1 at its
own node and 0 at the other two. (b) p = 1 L0 + 3 L1 + 7 L2 = x^2 + x + 1 goes through (0, 1), (1, 3), (2, 7).
"""
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def halo_ticks(c, n0=0):
    """Put a white halo under the labels that axes() added after item n0, so a curve does not run through them."""
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True

L0 = lambda x: (x - 1) * (x - 2) / 2
L1 = lambda x: -x * (x - 2)
L2 = lambda x: x * (x - 1) / 2
for i, L in enumerate((L0, L1, L2)):
    assert [L(Fr(t)) for t in range(3)] == [1 if t == i else 0 for t in range(3)]
p = lambda x: x * x + x + 1
for t in range(-3, 5):
    assert 1 * L0(Fr(t)) + 3 * L1(Fr(t)) + 7 * L2(Fr(t)) == p(t)


@figure("s17-rft-lagrange", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt="Two panels. On the left, three parabolas over the numbers 0, 1 and 2: each one has the height 1 at one of the numbers and crosses the x-axis at the other two. On the right, the parabola y equals x squared plus x plus 1 through the marked points (0, 1), (1, 3) and (2, 7).")
def lagrange(a, b):
    _n = len(a.items)
    a.axes(-0.6, 2.6, -1.2, 2.2, xticks=[1, 2], yticks=[1], grid=True)
    halo_ticks(a, _n)
    for L, col, t, name, ps in ((L0, "series1", 0, "L_0", "above right"), (L1, "series2", 1, "L_1", "above"), (L2, "series3", 2, "L_2", "above left")):
        a.function(L, -0.5, 2.5, color=col, ymax=2.2)
        a.point((t, 1), color=col, r=2.0)
        a.label((t, 1), name, pos=ps, size="footnotesize", color=col)
    b.axes(-0.6, 2.6, -1, 9, xticks=[1, 2], yticks=[1, 3, 7], grid=True, yticklabels=["", "3", "7"])
    b.function(p, -0.5, 2.5, color="series1", ymax=9)
    for t in range(3):
        b.point((t, p(t)), color="ink", r=2.0)
    b.label((2, 7), "(2, 7)", pos="left", size="footnotesize")
    b.label((1, 3), "(1, 3)", pos="above left", size="footnotesize")
    b.label((0, 1), "(0, 1)", pos="above left", size="footnotesize")
