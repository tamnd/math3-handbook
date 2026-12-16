"""G1, Chapter 2, fig:tmap-sequential. A map that keeps limits of sequences and is not continuous.

Top: the real line with the cocountable topology. The set U = R minus {x_n : n >= 1}, with x_n = 1/n, has a countable
complement, so it is open; it holds 0 and no x_n, so x_n does not tend to 0. Bottom: the real line with the discrete
topology, where {0} is open. The identity map sends the top line to the bottom one; the preimage of {0} is {0}, which is
not open in the top line, since its complement is not countable. The program checks the drawn points.
"""

from mhb.figlib import FULL, figure

XS = [1 / n for n in range(1, 9)]
assert all(x > 0 for x in XS) and XS == sorted(XS, reverse=True)
SC = 3.2                          # the drawn length of one unit
X0, X1 = -0.55, 1.35              # the drawn window of the line, in units
TOP, BOT = 1.0, -0.6
ALT = ("Two horizontal copies of the real line. The top one, the cocountable line, is drawn thick except at hollow "
       "dots at 1, 1/2, 1/3 and so on, which crowd towards 0; the thick part is the open set U, which holds 0. An "
       "arrow labelled id goes down to the bottom line, the discrete line, where the single point 0 is ringed as the "
       "open set {0}.")


@figure("g1-tmap-sequential", size=(FULL, 1.7), alt=ALT)
def sequential(c):
    c.view(X0 * SC - 1.6, X1 * SC + 0.4, -1.1, 1.6)
    c.segment((X0 * SC, TOP), (X1 * SC, TOP), color="accent", width=2.2)
    for x in XS:
        c.point((x * SC, TOP), r=1.4, hollow=True, color="accent")
    c.point((0, TOP), r=1.6)
    c.label((0, TOP), "0", pos="below", size="footnotesize", gap=3)
    c.label((1 * SC, TOP), "x_1", pos="above", size="footnotesize", gap=3)
    c.label((0.5 * SC, TOP), "x_2", pos="above", size="footnotesize", gap=3)
    c.label((X1 * SC, TOP), "U", pos="above", size="footnotesize", color="accent", gap=3)
    c.text((X0 * SC - 0.15, TOP), "cocountable", pos="left", size="footnotesize")
    c.segment((X0 * SC, BOT), (X1 * SC, BOT), color="ink", width=0.8)
    c.circle((0, BOT), 0.14, color="accent", width=0.8)
    c.point((0, BOT), r=1.6)
    c.label((0, BOT), r"\{0\}", pos="below", size="footnotesize", color="accent", gap=6)
    c.text((X0 * SC - 0.15, BOT), "discrete", pos="left", size="footnotesize")
    c.arrow((-0.9, TOP - 0.25), (-0.9, BOT + 0.25), width=0.6, label=r"\mathrm{id}", pos="left", at=0.5)
