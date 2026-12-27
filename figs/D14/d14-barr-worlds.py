"""D14, Chapter 9, fig:barr-worlds. Two oracles for P and NP."""

from mhb.figlib import figure, tint

ALT = ("Two panels. Left, with the title oracle TQBF: one shaded box with the text P with the oracle TQBF = NP with the oracle TQBF = PSPACE. "
       "Right, with the title oracle B: a small shaded box for the class P with the oracle B lies inside a larger box for the class NP with the oracle B. "
       "A point with the name L B is in the larger box and outside of the smaller one.")


@figure("d14-barr-worlds", size=(5.0, 1.65), alt=ALT)
def draw(c):
    c.text((2.3, 3.0), "oracle TQBF", size="small")
    c.rounded_rect(0.0, 0.7, 4.6, 1.9, 0.2, color="accent", width=0.9, fill=tint("accent", 0.8))
    c.label((2.3, 1.3), r"\mathrm{P}^{\mathrm{TQBF}} = \mathrm{NP}^{\mathrm{TQBF}} = \mathrm{PSPACE}", pos="center", size="small")
    c.text((8.0, 3.0), "oracle B", size="small")
    c.rounded_rect(5.7, 0.0, 10.3, 2.6, 0.2, color="ink", width=0.9)
    c.rounded_rect(5.95, 0.3, 7.95, 1.7, 0.2, color="accent", width=0.9, fill=tint("accent", 0.8))
    c.label((6.95, 1.0), r"\mathrm{P}^B", pos="center", size="small")
    c.label((6.25, 2.15), r"\mathrm{NP}^B", pos="center", size="small")
    c.point((9.0, 1.25), color="accent", r=2.6)
    c.label((9.0, 1.25), "L_B", pos="right", size="small")
    c.view(-0.2, 10.5, -0.15, 3.3)
