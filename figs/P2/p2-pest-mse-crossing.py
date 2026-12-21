"""P2, Chapter 3, fig:pest-mse-crossing (08-pest-comparison.md). Shrinking a normal mean: MSE against theta.

For a sample of size n from N(theta, sigma^2) with sigma^2/n = 1, the estimator c Xbar has the MSE
c^2 + (1 - c)^2 theta^2. The curves are c = 1 (the flat line at 1), c = 0.8 and c = 0.5, on theta in [-4, 4]. The
program checks the crossing points with the flat line: theta^2 = (1 + c)/(1 - c), so |theta| = 3 for c = 0.8 and
|theta| = sqrt(3) for c = 0.5, and that the constant estimator 0 (c = 0) has the MSE theta^2.
"""

import math

from mhb.figlib import FULL, figure, style


def mse(c, t):
    return c * c + (1 - c) ** 2 * t * t


for c, cross in ((0.8, 3.0), (0.5, math.sqrt(3))):
    assert abs(mse(c, cross) - 1) < 1e-12 and abs(math.sqrt((1 + c) / (1 - c)) - cross) < 1e-12
assert mse(0, 2.5) == 6.25

ALT = ("Three curves of the mean squared error against theta from minus 4 to 4. A flat line at 1 belongs to the "
       "sample mean. A parabola with its lowest point 0.64 at theta = 0 crosses the line at theta = minus 3 and 3. A "
       "steeper parabola with its lowest point 0.25 crosses the line at about minus 1.73 and 1.73.")


@figure("p2-pest-mse-crossing", size=(FULL, 2.0), aspect="auto", alt=ALT)
def crossing(a):
    a.axes(-4, 4, 0, 2.2, xlabel=r"\theta", ylabel=r"\mathrm{MSE}", xticks=[-4, -3, -2, -1, 1, 2, 3, 4],
           yticks=[1, 2], over=0.25, halo=True)
    a.segment((-4, 1), (4, 1), color="ink", width=style.VECTOR)
    a.function(lambda t: mse(0.8, t), -4, 4, color="accent")
    a.function(lambda t: mse(0.5, t), -2.6, 2.6, color="muted", width=style.VECTOR, dash="dashed")
    for t in (-3, 3):
        a.point((t, 1), color="accent", r=1.4)
    a.label((-4, 1), r"\overline{X}", pos="below right", size="scriptsize")
    a.label((-3.6, mse(0.8, -3.6)), r"0.8\,\overline{X}", pos="above right", color="accent", size="scriptsize")
    a.label((2.5, mse(0.5, 2.5)), r"0.5\,\overline{X}", pos="left", color="muted", size="scriptsize")
