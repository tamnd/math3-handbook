"""C21, Chapter 6, fig:bayg-purification. Purified matching pennies.

By prop:bayg-purified-pennies the thresholds are c_1 = (8 - 2e)/(16 + e^2) and c_2 = (8 + 2e)/(16 + e^2), and the
probabilities of H are p = 1 - c_1 and q = 1 - c_2. The program checks in exact arithmetic, at e = k/40 for
k = 1, ..., 40, that the thresholds solve the two equilibrium equations e c_1 = 4 c_2 - 2 and e c_2 = 2 - 4 c_1,
that they lie in (0, 1), and the values of the text at e = 1/10: c_1 = 780/1601, c_2 = 820/1601, p = 821/1601,
q = 781/1601.
"""

from fractions import Fraction as F

from mhb.figlib import figure


def values(e):
    c1 = (8 - 2 * e) / (16 + e * e)
    c2 = (8 + 2 * e) / (16 + e * e)
    return c1, c2, 1 - c1, 1 - c2


for k in range(1, 41):
    e = F(k, 40)
    c1, c2, p, q = values(e)
    assert e * c1 == 4 * c2 - 2 and e * c2 == 2 - 4 * c1
    assert 0 < c1 < 1 and 0 < c2 < 1
assert values(F(1, 10)) == (F(780, 1601), F(820, 1601), F(821, 1601), F(781, 1601))
assert values(F(1)) == (F(6, 17), F(10, 17), F(11, 17), F(7, 17))

ALT = ("A graph with epsilon across from 0 to 1 and values up from 0.3 to 0.7. Four curves start together at "
       "height 0.5 at epsilon = 0 and spread out to the right: p rises to 11/17, c_2 rises to 10/17, q falls to "
       "7/17 and c_1 falls to 6/17 at epsilon = 1. A thin dashed line marks the height 1/2.")


@figure("c21-bayg-purification", size=(3.6, 2.6), aspect="auto", alt=ALT)
def purification(pl):
    pl.view(-0.06, 1.25, 0.27, 0.75)
    pl.axes(0, 1, 0.3, 0.7, xlabel=r"\varepsilon", ylabel="", xticks=(0.5, 1), yticks=(0.4, 0.5, 0.6),
            origin=(0, 0.3), zero="", over=0.05)
    pl.segment((0, 0.5), (1, 0.5), color="muted", width=0.5, dash="dashed")
    names = ("c_1", "c_2", "p", "q")
    styles = (("accent", "solid"), ("accent", "dashed"), ("ink", "solid"), ("ink", "dashed"))
    for i, (name, (color, dash)) in enumerate(zip(names, styles)):
        pts = [(k / 200, float(values(F(k, 200))[i])) for k in range(0, 201)]
        pl.curve(pts, color=color, dash=dash, width=1.1)
        pl.label(pts[-1], name, pos="right", gap=3, size="footnotesize", color=color)
