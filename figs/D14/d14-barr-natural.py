"""D14, Chapter 9, fig:barr-natural. A natural and useful property in the set of all functions."""

from mhb.figlib import figure, tint

ALT = ("A large box with the title all functions of n variables. In its left part is a small box with the words small circuits. In its right part is a large shaded box with the name P n and the "
       "words large and easy to test. The two inner boxes do not meet. A point h is in the shaded box.")


@figure("d14-barr-natural", size=(4.2, 1.9), alt=ALT)
def draw(c):
    c.text((4.4, 3.95), "all functions of n variables", size="small")
    c.rounded_rect(0, 0, 8.8, 3.6, 0.25, color="ink", width=0.9)
    c.rounded_rect(0.4, 1.0, 2.7, 2.4, 0.2, color="ink", width=0.9, fill="light")
    c.text((1.55, 1.95), "small", size="small")
    c.text((1.55, 1.45), "circuits", size="small")
    c.rounded_rect(3.5, 0.4, 8.4, 3.2, 0.25, color="accent", width=0.9, fill=tint("accent", 0.8))
    c.label((4.2, 2.7), r"\mathcal{P}_n", pos="center", size="small")
    c.text((5.95, 1.75), "large, easy to test", size="small")
    c.point((7.5, 0.85), color="accent", r=2.6)
    c.label((7.5, 0.85), "h", pos="right", size="small")
    c.view(-0.1, 8.9, -0.1, 4.3)
