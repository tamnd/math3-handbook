"""N12, Chapter 5, fig:ston-laplace. The Laplace transform of a unitary orbit, for one point of the spectrum.

The proof of Stone's theorem writes the resolvent as the integral of exp(-t) exp(i t lambda). (a) The weight exp(-t)
and the integrand exp(-t) cos(3 t) on [0, 8]. (b) The partial integrals int_0^T exp(-t) exp(3 i t) dt for 0 <= T <= 8,
which equal (1 - exp((-1 + 3i) T)) / (1 - 3i) and spiral into 1/(1 - 3i) = 0.1 + 0.3i. The program checks the closed
form against the trapezoid rule and the limit.
"""

import numpy as np

from mhb.figlib import FULL, figure

LAM = 3.0
TS = np.linspace(0, 8, 1601)


def partial(T):
    return (1 - np.exp((-1 + 1j * LAM) * T)) / (1 - 1j * LAM)


LIMIT = 1 / (1 - 1j * LAM)
assert abs(LIMIT - (0.1 + 0.3j)) < 1e-15
FINE = np.linspace(0, 8, 160001)
for T in (0.5, 2.0, 8.0):
    m = FINE <= T
    num = np.trapezoid(np.exp((-1 + 1j * LAM) * FINE[m]), FINE[m])
    assert abs(num - partial(T)) < 1e-8
assert abs(partial(8.0) - LIMIT) < 2e-3
Z = partial(TS)
assert abs(Z.real.max() - 0.278) < 0.003 and abs(Z.imag.max() - 0.405) < 0.003 and Z.real.min() > -0.001

ALT = ("Two panels. Left: on [0, 8], the decaying curve exp(-t) and the damped oscillation exp(-t) cos 3t inside it. "
       "Right: in the complex plane, a curve that starts at 0, swings out to real part 0.28 and imaginary part 0.41, "
       "and spirals inward to the marked point 0.1 + 0.3i.")


@figure("n12-ston-laplace", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def laplace(a, b):
    a.axes(0, 8, -1, 1.1, xlabel="t", ylabel="", xticks=[2, 4, 6], yticks=[-1, 1])
    a.function(lambda t: float(np.exp(-t)), 0, 8, n=200, color="series2", width=0.8)
    a.function(lambda t: float(np.exp(-t) * np.cos(LAM * t)), 0, 8, n=400, color="series1")
    a.label((0.8, float(np.exp(-0.8))), "e^{-t}", pos="above right", size="scriptsize", color="series2")
    b.axes(-0.1, 0.45, -0.05, 0.5, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[0.1, 0.3],
           yticks=[0.1, 0.3], origin=(0, 0), over=0.04)
    b.curve([(float(z.real), float(z.imag)) for z in Z], color="series1")
    b.point((0.1, 0.3), color="series2")
    b.segment((0.105, 0.305), (0.3, 0.43), color="ink", width=0.4)
    b.label((0.3, 0.43), r"\tfrac{1}{1 - 3i} = 0.1 + 0.3i", pos="right", size="scriptsize")
    a.caption = r"$e^{-t}$ and $e^{-t} \cos 3t$"
    b.caption = r"$\int_0^T e^{-t} e^{3it} \, dt$"
