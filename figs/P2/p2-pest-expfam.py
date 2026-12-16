"""P2, Chapter 3, fig:pest-expfam (06-pest-exponential-families.md). The log-normalizer of the Poisson model.

In the natural parameter eta = log lambda the Poisson law is exp(eta x - A(eta))/x! with A(eta) = e^eta. The curve is
A on [-2, 1.6]; the tangent at eta_0 = log 2 has the slope A'(eta_0) = 2, the mean of the Poisson law with lambda = 2,
and the curvature A''(eta_0) = 2 is its variance. The program checks the slope and the second derivative by finite
differences against the mean and the variance computed from the Poisson probabilities.
"""

import math

from mhb.figlib import FULL, figure, style


def A(eta):
    return math.exp(eta)


E0 = math.log(2)
h = 1e-4
slope = (A(E0 + h) - A(E0 - h)) / (2 * h)
curv = (A(E0 + h) - 2 * A(E0) + A(E0 - h)) / h ** 2
pk = [math.exp(-2) * 2 ** k / math.factorial(k) for k in range(60)]
mean = sum(k * p for k, p in enumerate(pk))
var = sum((k - mean) ** 2 * p for k, p in enumerate(pk))
assert abs(slope - mean) < 1e-6 and abs(curv - var) < 1e-4 and abs(mean - 2) < 1e-12

ALT = ("An increasing convex curve, the exponential function A of eta, for eta from minus 2 to 1.6. At eta equal to "
       "log 2 the curve has height 2, and a straight tangent line there has the slope 2. A label says that the slope "
       "is the mean of the Poisson law with lambda equal to 2.")


@figure("p2-pest-expfam", size=(FULL, 2.0), aspect="auto", alt=ALT)
def expfam(a):
    a.axes(-2, 1.6, 0, 5, xlabel=r"\eta", ylabel=r"A(\eta)", xticks=[-2, -1, 1], yticks=[2, 4], over=0.2,
           origin=(0, 0))
    a.function(A, -2, 1.6, color="accent")
    a.segment((E0 - 1.0, 2 - 2 * 1.0), (E0 + 0.9, 2 + 2 * 0.9), color="ink", width=style.VECTOR)
    a.segment((E0, 0), (E0, 2), color="muted", width=style.CTRL, dash="dashed")
    a.point((E0, 2))
    a.label((E0, 0), r"\log 2", pos="below", size="footnotesize", gap=2.6)
    a.label((E0 + 0.5, 3), r"\text{slope } A'(\log 2) = 2 = E\,X", pos="right", size="scriptsize")
