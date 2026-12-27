"""S22, Chapter 4, fig:nor-rule (04-nor-any.md).

The 68-95-99.7 rule: the areas between mu - k sigma and mu + k sigma under a normal curve are 0.6827, 0.9545 and 0.9973
for k = 1, 2, 3, shaded in three tints.
"""
from mhb.figlib import FULL, figure

from s22_nor_draw import Phi, area_under, phi, scaled

SY = 10

W = {k: 2 * Phi(k) - 1 for k in (1, 2, 3)}
assert abs(W[1] - 0.6827) < 5e-5 and abs(W[2] - 0.9545) < 5e-5 and abs(W[3] - 0.9973) < 5e-5


@figure("s22-nor-rule", size=(FULL, 2.3), aspect="auto", alt="A normal curve over an axis marked mu minus 3 sigma up to mu plus 3 sigma. The band within one SD of the mean is shaded darkest, the bands from one to two SDs lighter, and from two to three SDs lightest. Braces above the curve show 68% for one SD, 95% for two SDs and 99.7% for three SDs.")
def rule(c):
    labels = [r"\mu - 3\sigma", r"\mu - 2\sigma", r"\mu - \sigma", r"\mu", r"\mu + \sigma", r"\mu + 2\sigma",
              r"\mu + 3\sigma"]
    c.axes(-3.8, 3.8, 0, 5.6, xlabel="", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], xticklabels=labels,
           yticks=(), origin=(-3.8, 0), zero="")
    for k, t in ((3, 0.88), (2, 0.78), (1, 0.62)):
        area_under(c, phi, -k, k, k=t, sy=SY)
    c.function(scaled(phi, SY), -3.8, 3.8, color="accent")
    for k, y, s in ((1, 4.3, "68\\%"), (2, 4.85, "95\\%"), (3, 5.4, "99.7\\%")):
        c.helper((k, SY * phi(k)), (k, y))
        c.helper((-k, SY * phi(k)), (-k, y))
        c.brace((-k, y), (k, y), s, size="footnotesize")
