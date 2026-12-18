"""A5, Chapter 6, fig:ftgt-x4-minus-2-square. D_4 as the symmetries of the square of roots of x^4 - 2.

delta = 2^(1/4). The roots delta, i delta, -delta, -i delta are the corners of a square. sigma: delta -> i delta,
i -> i, is the quarter turn; tau, complex conjugation, is the reflection in the real axis. The other reflections are
sigma^2 tau (in the imaginary axis), sigma tau (in the line y = x, swapping delta and i delta) and sigma^3 tau (in the
line y = -x). The program checks each reflection on the four corners, with composition read from right to left.
"""

import cmath

from mhb.figlib import figure

D = 2 ** 0.25
R = [D * 1j ** k for k in range(4)]
assert all(abs(z ** 4 - 2) < 1e-12 for z in R)


def sigma(z):
    return 1j * z


def tau(z):
    return z.conjugate()


def comp(*fs):
    def g(z):
        for f in reversed(fs):
            z = f(z)
        return z
    return g


close = lambda a, b: abs(a - b) < 1e-12
assert close(comp(sigma, tau)(R[0]), R[1]) and close(comp(sigma, tau)(R[1]), R[0])      # line y = x
assert close(comp(sigma, sigma, sigma, tau)(R[0]), R[3])                               # line y = -x
assert close(comp(sigma, sigma, tau)(R[1]), R[1]) and close(comp(sigma, sigma, tau)(R[0]), R[2])
assert abs(cmath.phase(R[1]) - cmath.pi / 2) < 1e-12

ALT = ("Four points on a circle at the corners of a square: delta on the positive real axis, i delta on the "
       "positive imaginary axis, minus delta and minus i delta. A curved arrow marks sigma, the quarter turn. Four "
       "dashed lines through the centre are the axes of the reflections: the real axis for tau, the imaginary axis "
       "for sigma squared tau, the line y equals x for sigma tau and the line y equals minus x for sigma cubed tau.")


@figure("a5-ftgt-x4-minus-2-square", size=(2.9, 2.9), alt=ALT)
def square(c):
    c.circle((0, 0), D, color="light", width=0.5)
    pts = [(z.real, z.imag) for z in R]
    c.polygon(pts, color="ink", width=0.7)
    L = 1.55
    for (dx, dy), lab, pos in (((1, 0), r"\tau", "right"), ((0, 1), r"\sigma^2\tau", "above"),
                               ((0.7071, 0.7071), r"\sigma\tau", "above right"),
                               ((0.7071, -0.7071), r"\sigma^3\tau", "below right")):
        c.segment((-L * dx, -L * dy), (L * dx, L * dy), color="muted", width=0.5, dash="dashed")
        c.label((L * dx, L * dy), lab, pos=pos, size="footnotesize", color="muted")
    names = [r"\delta", r"i\delta", r"-\delta", r"-i\delta"]
    where = ["below right", "above left", "below left", "below left"]
    for p, n, w in zip(pts, names, where):
        c.point(p, n, pos=w)
    c.arc((0, 0), 0.45, 15, 75, color="accent", width=0.8, arrow="->")
    c.label((0.47, 0.1), r"\sigma", pos="right", size="footnotesize",
            color="accent")
