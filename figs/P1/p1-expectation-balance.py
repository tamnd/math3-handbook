"""P1, Chapter 4, fig:exp-balance. The mean of a die as the point where its weights balance.

Each face k of the die carries a weight p(k), drawn as a bar on a beam. The beam balances on the triangle at the
mean sum k p(k): at 3.5 for a fair die in panel (a), and at 4.85 for the loaded die with the weights 0.05, 0.05, 0.1,
0.1, 0.2, 0.5 in panel (b). The program checks the two means and that the moments about each support are 0.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style, tint

FACES = range(1, 7)
FAIR = [Fr(1, 6)] * 6
LOADED = [Fr(5, 100), Fr(5, 100), Fr(1, 10), Fr(1, 10), Fr(2, 10), Fr(5, 10)]
assert sum(FAIR) == 1 and sum(LOADED) == 1
MEANS = [sum(k * p for k, p in zip(FACES, P)) for P in (FAIR, LOADED)]
assert MEANS == [Fr(7, 2), Fr(97, 20)]
for P, m in zip((FAIR, LOADED), MEANS):
    assert sum((k - m) * p for k, p in zip(FACES, P)) == 0
H = 3.0  # height of a bar per unit of weight

ALT = ("Two panels, each a horizontal beam with six bars on it at the positions 1 to 6. In the left panel the bars "
       "are equal and a triangle under the beam sits at 3.5. In the right panel the bars grow to the right, the bar "
       "at 6 is the largest, and the triangle sits at 4.85.")


@figure("p1-expectation-balance", size=(FULL, 1.9), panels=2, share=True, aspect="auto", alt=ALT)
def balance(a, b):
    for c, P, m, cap in ((a, FAIR, MEANS[0], "a fair die"), (b, LOADED, MEANS[1], "a loaded die")):
        for k, p in zip(FACES, P):
            h = float(p) * H
            c.polygon([(k - 0.3, 0.06), (k + 0.3, 0.06), (k + 0.3, 0.06 + h), (k - 0.3, 0.06 + h)],
                      fill=tint("accent", 0.75), color="accent", width=0.6)
            c.label((k, 0.06 + h), str(k), pos="above", size="footnotesize")
        c.polygon([(0.5, 0), (6.5, 0), (6.5, 0.06), (0.5, 0.06)], fill="ink", color="ink", width=0.5)
        x = float(m)
        c.polygon([(x, 0), (x - 0.18, -0.36), (x + 0.18, -0.36)], fill=tint("accent", 0.4), color="ink",
                  width=0.5)
        c.label((x, -0.36), f"{x:g}", pos="below", size="footnotesize")
        c.segment((0.3, -0.36), (6.7, -0.36), color="muted", width=style.CONSTR)
        c.caption = cap
