"""N9, Chapter 11, fig:pfs-dispersion. The dispersion relations of five equations on the line for k from 0 to 1.8.

The program checks that the slope of k - k^3 is 0 at k = 1/sqrt(3) = 0.577 and that each sample wave solves its
equation, by differences.
"""

import cmath
import math

from mhb.figlib import FULL, figure

BRANCH = {"transport": lambda k: k / 2, "wave": abs, "klein": lambda k: math.sqrt(k * k + 1),
          "schroedinger": lambda k: k * k, "kdv": lambda k: k - k ** 3}


def residual(name, k, h=1e-2):
    w = BRANCH[name](k)

    def u(x, t):
        return cmath.exp(1j * (k * x - w * t))

    ut = (u(0, h) - u(0, -h)) / (2 * h)
    utt = (u(0, h) - 2 + u(0, -h)) / h ** 2
    ux = (u(h, 0) - u(-h, 0)) / (2 * h)
    uxx = (u(h, 0) - 2 + u(-h, 0)) / h ** 2
    uxxx = (u(2 * h, 0) - 2 * u(h, 0) + 2 * u(-h, 0) - u(-2 * h, 0)) / (2 * h ** 3)
    return {"transport": ut + ux / 2, "wave": utt - uxx, "klein": utt - uxx + 1, "schroedinger": 1j * ut + uxx,
            "kdv": ut + ux + uxxx}[name]


assert all(abs(residual(name, k)) < 2e-3 for name in BRANCH for k in (0.4, 1.1, 1.6))
KC = 1 / math.sqrt(3)
assert f"{KC:.3f}" == "0.577" and abs(1 - 3 * KC ** 2) < 1e-15

ALT = ("Five curves omega against k from 0 to 1.8. The line k/2 and the steeper line k begin at 0. The curve "
       "sqrt(k^2 + 1) begins at 1 with the slope 0 and comes near to the line k. The parabola k^2 crosses the line k "
       "at k = 1 and is the highest curve at the end. The curve k - k^3 rises to 0.385 at k = 0.577, where a short "
       "horizontal line touches it, and then falls below 0 after k = 1.")


@figure("n9-pfs-dispersion", size=(FULL * 0.75, 2.7), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 1.8, -0.6, 3.1, xlabel="k", ylabel=r"\omega", xticks=[KC, 1], xticklabels=[r"\frac{1}{\sqrt3}", "1"],
           yticks=[1, 2, 3], over=0.06, zero="")
    end = 1.0
    while BRANCH["kdv"](end) > -0.6:
        end += 0.001
    for name, stop, color, dash in (("transport", 1.8, "muted", "solid"), ("wave", 1.8, "ink", "solid"),
                                    ("klein", 1.8, "series1", "solid"), ("schroedinger", 1.75, "series2", "solid"),
                                    ("kdv", end, "series2", "dashed")):
        c.function(BRANCH[name], 0, stop, n=200, color=color, width=1.3, dash=dash)
    top = BRANCH["kdv"](KC)
    c.path([(KC - 0.17, top), (KC + 0.17, top)], color="ink", width=0.7)
    c.helper((KC, 0), (KC, top))
    c.label((1.8, 0.9), r"\frac{k}{2}", pos="right", size="footnotesize", color="muted")
    c.label((1.8, 1.75), "k", pos="right", size="footnotesize")
    c.label((0.55, BRANCH["klein"](0.55)), r"\sqrt{k^2 + 1}", pos="above", size="footnotesize", color="series1", gap=4)
    c.label((1.75, BRANCH["schroedinger"](1.75)), "k^2", pos="right", size="footnotesize", color="series2")
    c.label((end, -0.5), "k - k^3", pos="right", size="footnotesize", color="series2", gap=4)
