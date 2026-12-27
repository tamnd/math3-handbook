"""N24, Chapter 6, fig:plem-approach. The Cauchy integral on a normal to an ellipse.

The ellipse is gamma(s) = 2 cos s + i sin s, the density is Re tau, and the normal starts at t = gamma(1). The closed form
is 2z/3 inside and -2(z - sqrt(z^2 - 3))/3 outside. The program checks it against the trapezoidal rule, and it checks the
jump and the principal value.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def gamma(s):
    return complex(2 * math.cos(s), math.sin(s))


def speed(s):
    return complex(-2 * math.sin(s), math.cos(s))


T = gamma(1)


def z(rho):
    return T + 1j * rho * speed(1)


def phi(rho):
    w = z(rho)
    if rho > 0:
        return 2 * w / 3
    return -2 / 3 * (w - cmath.sqrt(w - math.sqrt(3)) * cmath.sqrt(w + math.sqrt(3)))


def rule(w, n=2000, skip=None):
    """The trapezoidal rule. With skip it uses the odd nodes around the parameter skip, which gives the principal value."""
    h = 2 * math.pi / n
    if skip is None:
        nodes, weight = (i * h for i in range(n)), h
    else:
        nodes, weight = (skip + i * h for i in range(1, n, 2)), 2 * h
    return sum(gamma(s).real * speed(s) / (gamma(s) - w) for s in nodes) * weight / (2j * math.pi)


for _r in (-0.45, -0.1, 0.1, 0.45):
    assert abs(rule(z(_r)) - phi(_r)) < 1e-9
IN, OUT, MEAN = phi(1e-12), phi(-1e-12), rule(T, skip=1.0)
assert abs(IN - OUT - T.real) < 1e-9 and abs((IN + OUT) / 2 - MEAN) < 1e-9

ALT = ("Two graphs over the position rho on a normal, from the outside on the left to the inside on the right. The real part "
       "falls slowly to minus 0.36, jumps to 0.72 at rho = 0 and falls slowly. The imaginary part goes through 0.56 without "
       "a jump, with a corner there. A hollow circle at 0.18 marks the mean of both limits of the real part.")


@figure("n24-plem-approach", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def approach(c):
    c.axes(-0.5, 0.56, -0.5, 0.9, xlabel=r"\rho", ylabel="", xticks=[-0.5, 0.5], yticks=[0.5], over=0.06, zero="")
    for part, color in ((lambda w: w.real, "series1"), (lambda w: w.imag, "series2")):
        c.function(lambda r: part(phi(r)), -0.5, -1e-9, n=120, color=color, width=1.3)
        c.function(lambda r: part(phi(r)), 1e-9, 0.5, n=120, color=color, width=1.3)
    c.points([(0, IN.real), (0, OUT.real)], color="series1", r=1.7)
    c.point((0, MEAN.real), color="series1", hollow=True, r=2.3)
    c.label((-0.3, phi(-0.3).real), r"\operatorname{Re} \Phi", pos="above", size="footnotesize", color="series1", gap=4)
    c.label((-0.3, phi(-0.3).imag), r"\operatorname{Im} \Phi", pos="above", size="footnotesize", color="series2", gap=5)
    c.label((0, IN.real), r"\Phi^+", pos="above right", size="footnotesize", color="series1", gap=3)
    c.label((0, OUT.real), r"\Phi^-", pos="below right", size="footnotesize", color="series1", gap=3)
    c.text((0.3, 0.85), "inside", size="footnotesize", color="muted")
    c.text((-0.3, 0.85), "outside", size="footnotesize", color="muted")
