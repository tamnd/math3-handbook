"""P1, Chapter 2, fig:cp-prosecutor. The two conditional probabilities of the prosecutor's fallacy.

A city has 1000001 adults; one is guilty, and an innocent person matches the trace with probability 1/100000. (a) The
one million innocent people as a large box, with the about 10 who match as dots in one corner. (b) The 11 people who
match: one guilty person in the accent colour and 10 innocent people. The program checks that 1/(1 + Nq) = 1/11.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style, tint

N, q = 1_000_000, Fraction(1, 100_000)
match_innocent = N * q
assert match_innocent == 10 and 1 / (1 + N * q) == Fraction(1, 11)

ALT = ("Two panels. On the left a large box labelled one million innocent people, with ten small dots in its lower "
       "right corner labelled 10 match. On the right eleven squares in a row of people who match: one shaded square, "
       "guilty, and ten plain squares, innocent.")


@figure("p1-prosecutor", size=(FULL, 1.9), panels=2, share=False, ratios=(1, 1.25), alt=ALT)
def prosecutor(a, b):
    a.polygon([(0, 0), (4, 0), (4, 3), (0, 3)], fill=tint("muted", 0.85), color="ink", width=style.VECTOR)
    a.text((2, 1.9), "1 000 000 innocent", size="footnotesize")
    for i in range(int(match_innocent)):
        a.point((3.1 + 0.18 * (i % 5), 0.25 + 0.18 * (i // 5)), r=1.1)
    a.text((3.45, 0.55), "10 match", pos="above", size="scriptsize")
    a.caption = r"$\mathbb{P}(\text{match} \mid \text{innocent}) = 1/100000$"
    for i in range(11):
        g = 0.08
        guilty = i == 0
        b.polygon([(i + g, g), (i + 1 - g, g), (i + 1 - g, 1 - g), (i + g, 1 - g)],
                  fill=tint("accent", 0.45) if guilty else "white", color="ink", width=style.VECTOR)
    b.brace((1, 1.1), (11, 1.1), r"\text{10 innocent}", size="footnotesize")
    b.label((0.5, 0), r"\text{guilty}", pos="below", size="footnotesize", color="accent")
    b.text((5.5, -0.9), "the 11 people who match", size="footnotesize")
    b.caption = r"$\mathbb{P}(\text{innocent} \mid \text{match}) = 10/11$"
