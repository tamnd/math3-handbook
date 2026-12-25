"""T8, Chapter 5, fig:dgsc-circles. The zeros 1, ..., m and the circle of integration for m = 4, q = 8, r = 8.

The program checks that the radius m(1 + r/q) is 8 and that the smallest distance from the circle to a zero is mr/q = 4.
"""

from cmath import exp, pi

from mhb.figlib import figure

M, Q, R = 4, 8, 8
T = M * (1 + R / Q)
ZEROS = range(1, M + 1)
DIST = min(abs(T * exp(2j * pi * k / 720) - l) for k in range(720) for l in ZEROS)
assert T == 8 and abs(DIST - M * R / Q) < 1e-12 and DIST > 3.99

ALT = ("The complex plane with a circle of radius 8 around 0. Four points at 1, 2, 3, 4 on the real axis inside it. A double "
       "arrow of length 4 goes from the point 4 to the circle at 8.")


@figure("t8-dgsc-circles", size=(3.6, 3.5), alt=ALT)
def plot(c):
    c.view(-9.6, 10.6, -9.4, 9.8)
    c.axes(-9.2, 9.9, -9, 9.3, xlabel="", ylabel="", xticks=(), yticks=(), over=0.05, zero="0")
    c.circle((0, 0), T, color="series1", width=1)
    for k in ZEROS:
        c.point((k, 0), color="series2", r=2.3)
        c.label((k, 0), str(k), pos="above", size="footnotesize", gap=4)
    c.arrow((6, -1.1), (8, -1.1), color="series3", width=0.8)
    c.arrow((6, -1.1), (4, -1.1), color="series3", width=0.8)
    c.label((6, -1.1), r"\tfrac{mr}{q} = 4", pos="below", color="series3", size="footnotesize", gap=5)
    z = T * exp(1j * 2.3)
    c.arrow((0, 0), (z.real, z.imag), color="muted", width=0.6)
    c.label((z.real / 2, z.imag / 2), "t = 8", pos="above right", size="footnotesize", halo=True)
