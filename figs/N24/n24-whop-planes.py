"""N24, Chapter 9, fig:whop-planes. Zeros and poles of the symbols for (3/8) exp(-|x|) and (3/4) exp(-|x|) cos x.

The first symbol is (w^2 + 1/4)/(w^2 + 1). The second one is 1 - (3/4)(1/((w - 1)^2 + 1) + 1/((w + 1)^2 + 1)). The program
finds the zeros of the second one as the roots of a polynomial of degree 4 and compares them with the exact values.
"""

import numpy as np

from mhb.figlib import FULL, figure

P = np.polynomial.Polynomial
A, B = P([2, -2, 1]), P([2, 2, 1])                     # (w - 1)^2 + 1 and (w + 1)^2 + 1
TOP = A * B - 0.75 * (A + B)

ZEROS = [np.array([0.5j, -0.5j]), TOP.roots()]
POLES = [np.array([1j, -1j]), (A * B).roots()]
s, h = np.sqrt(7 / 8), 1 / (2 * np.sqrt(2))
assert np.allclose(sorted(ZEROS[1], key=lambda z: (round(z.real, 6), z.imag)), [-s - 1j * h, -s + 1j * h, s - 1j * h, s + 1j * h])
assert np.allclose(sorted(POLES[1], key=lambda z: (round(z.real, 6), z.imag)), [-1 - 1j, -1 + 1j, 1 - 1j, 1 + 1j])
x = np.linspace(0, 40, 400001)
for w in (0.0, 0.7, 2.0):                               # the second symbol again, from the kernel
    k = np.trapezoid(1.5 * np.exp(-x) * np.cos(x) * np.cos(w * x), x)
    assert np.isclose(1 - k, TOP(w) / (A * B)(w), atol=1e-6)

ALT = ("Two panels with the real axis and the imaginary axis. Left, circles at plus and minus i/2 and crosses at plus and minus "
       "i. Right, four circles near plus and minus 0.94 plus and minus 0.35 i, and four crosses at plus and minus 1 plus and "
       "minus i. In both panels the marks above the real axis belong to sigma minus, and the marks below it to sigma plus.")
E = 0.075


@figure("n24-whop-planes", size=(FULL * 0.95, 2.3), panels=2, alt=ALT)
def planes(*panels):
    for c, zeros, poles in zip(panels, ZEROS, POLES):
        c.view(-2.05, 2.05, -1.45, 1.5)
        c.arrow((-1.95, 0), (1.95, 0), color="muted", width=0.7)
        c.arrow((0, -1.4), (0, 1.45), color="muted", width=0.7)
        c.label((1.95, 0), r"\operatorname{Re} \omega", pos="above left", size="scriptsize", gap=2)
        for z in zeros:
            c.circle((z.real, z.imag), 0.075, color="series1", width=1.1)
        for z in poles:
            for d in (1, -1):
                c.segment((z.real - E, z.imag - d * E), (z.real + E, z.imag + d * E), color="series2", width=1.1)
        c.label((-1.95, 1.2), r"\sigma_-", pos="right", size="footnotesize", gap=0)
        c.label((-1.95, -1.2), r"\sigma_+", pos="right", size="footnotesize", gap=0)
    panels[0].label((0, 0.5), r"\frac i2", pos="right", size="footnotesize", gap=5)
    panels[0].label((0, 1), r"i", pos="right", size="footnotesize", gap=5)
    panels[0].label((0, -0.5), r"-\frac i2", pos="right", size="footnotesize", gap=5)
    panels[0].label((0, -1), r"-i", pos="right", size="footnotesize", gap=5)
    panels[1].label((1, 1), "1 + i", pos="right", size="footnotesize", gap=5)
    panels[1].label((1, -1), "1 - i", pos="right", size="footnotesize", gap=5)
