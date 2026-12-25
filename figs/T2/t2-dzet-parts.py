"""T2, Chapter 10, fig:dzet-parts. The factors of the residue of the Dedekind zeta function, with meaning and chapter.

The program checks the formula for Q(sqrt 5): the residue 2 log e/sqrt 5 is 0.4304, and it is the value of the L-series
of the character modulo 5 at s = 1.
"""

import math

from mhb.figlib import FULL, figure

r1, r2, h, reg, w, disc = 2, 0, 1, math.log((1 + math.sqrt(5)) / 2), 2, 5
RESIDUE = 2 ** r1 * (2 * math.pi) ** r2 * h * reg / (w * math.sqrt(disc))
CHI = (0, 1, -1, -1, 1)
assert abs(RESIDUE - 0.4304) < 5e-5
assert abs(sum(CHI[m % 5] / m for m in range(1, 200001)) - RESIDUE) < 1e-4

ALT = ("The residue as a fraction. Lines join the factors above the bar to the words signature (Chapter 1), class number "
       "(Chapter 6) and regulator (Chapter 7), and the factors below the bar to the words roots of unity (Chapter 1) and "
       "discriminant (Chapter 2).")

TOP = [(1.95, r"2^{r_1}(2\pi)^{r_2}", "signature", "Chapter 1", 0.5), (3.55, "h_K", "class number", "Chapter 6", 3.55),
       (4.35, "R_K", "regulator", "Chapter 7", 6.5)]
LOW = [(2.35, "w_K", "roots of unity", "Chapter 1", 1.1), (3.6, r"\sqrt{\lvert d_K\rvert}", "discriminant", "Chapter 2", 5.6)]


@figure("t2-dzet-parts", size=(5.05, 2.2), alt=ALT)
def plot(c):
    c.view(-2.5, 7.9, -2.35, 2.35)
    c.label((-2.4, 0), r"\displaystyle\lim_{s\to1}\,(s-1)\zeta_K(s) \;=", pos="right", gap=0, box=(1.75, 0.3))
    c.segment((1.0, 0), (4.8, 0), color="ink", width=0.6)
    for x, tex, word, chapter, tx in TOP:
        c.label((x, 0.36), tex, pos="center", color="accent")
        c.segment((x, 0.72), (tx, 1.25), color="muted", width=0.5)
        c.text((tx, 2.02), word, size="footnotesize")
        c.text((tx, 1.55), chapter, size="footnotesize", color="muted")
    for x, tex, word, chapter, tx in LOW:
        c.label((x, -0.4), tex, pos="center", color="accent")
        c.segment((x, -0.78), (tx, -1.25), color="muted", width=0.5)
        c.text((tx, -1.55), word, size="footnotesize")
        c.text((tx, -2.02), chapter, size="footnotesize", color="muted")
