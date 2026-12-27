"""P1, Chapter 3, fig:rv-cdf-mixed. The waiting time at a traffic light: a jump and a ramp.

The light is green for 1 minute and red for 2 minutes, and a car arrives at a time uniform in the cycle of 3 minutes.
The wait W is 0 with probability 1/3, and for 0 <= w <= 2 we have F(w) = 1/3 + w/3. The program checks the value at
w = 1 by the length of the arrival times that give a wait of at most 1.
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure


def F(w):
    if w < 0:
        return Fraction(0)
    return min(Fraction(1, 3) + Fraction(w) / 3, Fraction(1))


# arrival s uniform in [0, 3): green on [0, 1) gives wait 0, red on [1, 3) gives wait 3 - s
assert F(1) == Fraction(1, 3) + Fraction(1, 3)      # green, or red with s in [2, 3)
assert F(0) - F(-0.001) == Fraction(1, 3)

ALT = ("A graph on axes from -1 to 3. It is 0 left of 0, jumps at 0 to 1/3 (hollow dot below, full dot above), rises "
       "in a straight line to 1 at w = 2, and stays at 1. A brace at the jump is labelled P(W = 0).")

H = 2.0


@figure("p1-cdf-mixed", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def mixed(c):
    c.axes(-1.0, 3.2, 0, H, xlabel="w", ylabel="F(w)", xticks=[-1, 1, 2, 3], yticks=[H / 3, H],
           yticklabels=[r"\tfrac13", "1"], origin=(0, 0))
    c.curve([(-1.0, 0), (0, 0)])
    c.curve([(0, H / 3), (2, H), (3.2, H)])
    c.point((0, 0), hollow=True, color="accent")
    c.point((0, H / 3), color="accent")
    c.brace((0.12, H / 3), (0.12, 0), r"\mathbb{P}(W = 0)", size="footnotesize")
    c.construction((2, 0), (2, H), dash="dashed")
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=2.6)
