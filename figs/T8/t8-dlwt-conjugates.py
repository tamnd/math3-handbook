"""T8, Chapter 4, fig:dlwt-conjugates. The exponents 0, 2^(1/3), 1 + i and their conjugates in the complex plane.

The program checks that the conjugates are the roots of x, x^3 - 2 and x^2 - 2x + 2.
"""

from cmath import exp, pi

from mhb.figlib import figure

C = 2 ** (1 / 3)
W = exp(2j * pi / 3)
FILLED = {0: ("0", "below left"), C: (r"\sqrt[3]{2}", "below right"), 1 + 1j: ("1 + i", "above right")}
HOLLOW = {C * W: (r"\sqrt[3]{2}\,\omega", "above left"), C * W ** 2: (r"\sqrt[3]{2}\,\omega^2", "below left"),
          1 - 1j: ("1 - i", "below right")}
for z in (C, C * W, C * W ** 2):
    assert abs(z ** 3 - 2) < 1e-12
for z in (1 + 1j, 1 - 1j):
    assert abs(z * z - 2 * z + 2) < 1e-12

ALT = ("The complex plane with three filled points 0, the real cube root of 2 and 1 + i, and three hollow points: the two "
       "other cube roots of 2, which form a triangle with the real one, and 1 - i below 1 + i.")


@figure("t8-dlwt-conjugates", size=(4.0, 2.7), alt=ALT)
def plot(c):
    c.view(-2.1, 2.3, -1.6, 1.6)
    c.axes(-1.7, 1.9, -1.4, 1.4, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.1, zero="")
    tri = [C, C * W, C * W ** 2]
    c.path([(z.real, z.imag) for z in map(complex, tri)], color="series1", width=0.5, dash="dashed", closed=True)
    c.segment((1, 1), (1, -1), color="series2", width=0.5, dash="dashed")
    for hollow, group in ((False, FILLED), (True, HOLLOW)):
        for z, (t, pos) in group.items():
            z = complex(z)
            col = "ink" if z == 0 else "series2" if abs(z.real - 1) < 1e-9 else "series1"
            c.point((z.real, z.imag), t, pos=pos, color=col, hollow=hollow, r=2.2, size="footnotesize")
