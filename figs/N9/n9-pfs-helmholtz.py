"""N9, Chapter 11, fig:pfs-helmholtz. The outgoing wave E_k = e^{ikr}/(4 pi r) for k = 2 pi, and Sommerfeld's condition.

(a) r Re(E_k e^{-ikt}) at three times. (b) r |u_r - iku| for E_k and its conjugate. The program computes the derivative
by differences and checks it against 1/(4 pi r) and sqrt(4k^2 + 1/r^2)/(4 pi).
"""

import cmath
import math

from mhb.figlib import FULL, figure

K = 2 * math.pi


def out(r):
    return cmath.exp(1j * K * r) / (4 * math.pi * r)


def inn(r):
    return out(r).conjugate()


def defect(u, r, h=1e-5):
    return r * abs((u(r + h) - u(r - h)) / (2 * h) - 1j * K * u(r))


for r0 in (0.2, 0.7, 1.0, 3.0):
    assert abs(defect(out, r0) - 1 / (4 * math.pi * r0)) < 1e-7
    assert abs(defect(inn, r0) - math.sqrt(4 * K * K + 1 / r0 ** 2) / (4 * math.pi)) < 1e-7
assert abs(2 * K / (4 * math.pi) - 1) < 1e-15
A = 1 / (4 * math.pi)

ALT = ("Two panels against r from 0 to 3. (a) Three equal waves of the length 1 and the height 0.08. The crests at the "
       "times 0, 1/8 and 1/4 are at r = 1, 1.125 and 1.25. (b) The lower curve falls from 0.8 at r = 0.1 to "
       "0.03 at r = 3. The upper dashed curve falls from 1.3 to 1 and is almost constant from r = 0.5 on.")


@figure("n9-pfs-helmholtz", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(left, right):
    left.axes(0, 3.2, -0.09, 0.12, xlabel="", ylabel="", xticks=[1, 2, 3], yticks=[A, -A],
              yticklabels=[r"\frac{1}{4\pi}", r"-\frac{1}{4\pi}"], over=0.012, zero="", bare=("x1", "x2", "x3"))
    left.label((3.2, 0), "r", pos="right", gap=2)
    for x in (1, 2, 3):
        left.label((x, -A), str(x), pos="below", size="footnotesize", gap=4)
    for t, name, color, dash in ((0, "0", "muted", "solid"), (1 / 8, r"\frac18", "series1", "dashed"),
                                 (1 / 4, r"\frac14", "series2", "solid")):
        left.function(lambda r, t=t: (r * out(r) * cmath.exp(-1j * K * t)).real if r else A * math.cos(K * t),
                      0, 3, n=300, color=color, width=1.3, dash=dash)
        left.label((2 + t, A), name, pos="above", size="footnotesize", color=color, gap=3)
    left.caption = r"$r \operatorname{Re}(E_k e^{-ikt})$"
    right.axes(0, 3.2, 0, 1.3, xlabel="r", ylabel="", xticks=[1, 2, 3], yticks=[1], over=0.05, zero="")
    right.helper((0, 1), (3, 1))
    right.function(lambda r: defect(inn, r), 0.1, 3, n=300, color="series2", width=1.3, dash="dashed")
    right.function(lambda r: defect(out, r), A / 1.3, 3, n=300, color="series1", width=1.3)
    right.label((1.6, 1), r"u = \overline{E_k}", pos="below", size="footnotesize", color="series2", gap=4)
    right.label((1.6, defect(out, 1.6)), "u = E_k", pos="above", size="footnotesize", color="series1", gap=4)
    right.caption = r"$r|\partial_r u - iku|$"
