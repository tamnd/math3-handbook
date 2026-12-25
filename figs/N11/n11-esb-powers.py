"""N11, Chapter 1, fig:esb-powers. For which (a, p) is |x|^(-a) in W^{1,p} of the unit ball of space?

The integral of r^(-(a+1)p) r^2 over (0, 1) is finite for (a + 1) p < 3. The program checks the two marked points by
the ratio of the energies of two dyadic shells, which is 2^((a+1)p - 3).
"""

from mhb.figlib import FULL, figure

N = 3


def shell(q, j, n=2000):
    """The integral of r^(2 - q) over 2^(-j-1) < r < 2^(-j)."""
    a, b = 2.0 ** (-j - 1), 2.0 ** (-j)
    h = (b - a) / n
    return h * sum((a + (i + 0.5) * h) ** (N - 1 - q) for i in range(n))


for a, inside in ((0.4, True), (0.6, False)):
    q = (a + 1) * 2
    ratio = shell(q, 9) / shell(q, 8)
    assert abs(ratio - 2 ** (q - N)) < 1e-5 and (ratio < 1) is inside

AM, PM = 2.2, 3.4
ALT = ("A quarter plane with a horizontal a axis from 0 to 2 and a vertical p axis from 1 to 3. A shaded region lies "
       "below a falling curve from the point (0, 3) to the point (2, 1). A dashed curve lies above it and comes down to "
       "(2.2, 1.36). On the dotted horizontal line p = 2 a filled point at a = 0.4 is inside the region, and a hollow "
       "point at a = 0.6 is outside.")


@figure("n11-esb-powers", size=(FULL * 0.7, 2.5), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, AM, 1, PM, xlabel="a", ylabel="p", xticks=[0.5, 1, 2], yticks=[1, 2, 3], over=0.12, origin=(0, 1))
    low = [(2 * i / 100, N / (2 * i / 100 + 1)) for i in range(101)]
    c.polygon(low + [(0, 1)], fill="accent!15", color="accent!15", width=0.2)
    c.path(low, color="accent", width=1.4)
    a0 = N / PM
    c.path([(a0 + (AM - a0) * i / 100, N / (a0 + (AM - a0) * i / 100)) for i in range(101)], color="ink", width=1.0,
           dash="dashed")
    c.segment((0, 2), (AM, 2), color="muted", width=0.5, dash="dotted")
    c.point((0.4, 2), color="ink", r=1.9)
    c.point((0.6, 2), color="ink", hollow=True, r=1.9)
    c.label((1.12, N / 2.12), "(a + 1) p = 3", pos="below left", size="footnotesize", color="accent", gap=3, halo=True)
    c.label((1.2, N / 1.2), "a p = 3", pos="above right", size="footnotesize", gap=2)
