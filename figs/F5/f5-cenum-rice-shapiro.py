"""F5, Chapter 8, fig:cenum-rice-shapiro. A function and the finite part that puts it in a c.e. class.

The function is psi(x) = (x^2 + 3) mod 7 and the class is that of the partial functions that take the value 0. The
program checks the values drawn for x = 0, ..., 9, that the first 0 is at x = 2, and that theta, psi on {0, 1, 2},
takes the value 0 while psi on {0, 1} does not.
"""

from mhb.figlib import FILL, FULL, figure, tint

N = 10
PSI = [(x * x + 3) % 7 for x in range(N)]
assert PSI == [3, 4, 0, 5, 5, 0, 4, 3, 4, 0]
FIRST = PSI.index(0)
assert FIRST == 2 and 0 in PSI[:FIRST + 1] and 0 not in PSI[:FIRST]

ALT = ("Axes with x from 0 to 9 and values from 0 to 6. Dots mark psi(x) = (x^2 + 3) mod 7: 3, 4, 0, 5, 5, 0, 4, 3, "
       "4, 0. The dots at x = 0, 1, 2 are filled and lie in a shaded band marked theta; the others are hollow. The "
       "dot at (2, 0) is ringed and marked: theta takes the value 0, so theta is in C.")


@figure("f5-cenum-rice-shapiro", size=(FULL * 0.9, 1.9), alt=ALT)
def rice_shapiro(c):
    c.view(-1.0, 15.5, -1.3, 7.6)
    c.path([(-0.4, -0.3), (2.4, -0.3), (2.4, 6.6), (-0.4, 6.6)], closed=True, color=None, fill=tint("accent", 0.88), layer=FILL)
    c.axes(0, N - 0.5, 0, 6.5, xlabel="x", ylabel="", xticks=range(N), yticks=range(0, 7, 2), over=0.4, halo=True)
    for x, y in enumerate(PSI):
        c.point((x, y), color="accent" if x <= FIRST else "ink", hollow=x > FIRST, r=2.0)
    c.circle((FIRST, 0), 0.45, color="accent", width=0.6)
    c.label((1.0, 6.6), r"\theta", pos="above", size="footnotesize", color="accent")
    c.label((5.0, 6.6), r"\psi(x) = (x^2 + 3) \bmod 7", pos="above", size="footnotesize")
    c.label((10.6, 4.6), r"\mathcal{C} = \{ \psi : \psi \text{ takes the value } 0 \}", pos="right", size="scriptsize")
    c.label((10.6, 3.0), r"\theta = \psi \text{ on } \{0, 1, 2\}", pos="right", size="scriptsize")
    c.label((10.6, 1.6), r"\theta(2) = 0, \text{ so } \theta \in \mathcal{C}", pos="right", size="scriptsize",
            color="accent")
