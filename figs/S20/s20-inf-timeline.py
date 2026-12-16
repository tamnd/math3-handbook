"""S20, Chapter 10, fig:inf-timeline (notes.md).

A time line from 600 BC to AD 1900, one century drawn 0.4 units. Marks: Zeno of Elea born around 490 BC (an estimate,
from the Stanford Encyclopedia of Philosophy), Oresme's Questions on Euclid about 1350 (Mazet 2003), and Euler's paper
on the harmonic series, written 1734, and the Basel problem, 1735 (Euler Archive E43, MacTutor).
"""
from mhb.figlib import FULL, figure

S = 0.004                     # one year is 0.004 units, so a century is 0.4
EVENTS = [(-490, r"about 490 BC", "Zeno born"), (1350, "about 1350", "Oresme"),
          (1734, "1734 and 1735", "Euler")]
years = [e[0] for e in EVENTS]
assert years == sorted(years)


@figure("s20-inf-timeline", size=(FULL * 0.9, 0.9), aspect="equal", alt="A time line from 600 BC to 1900. Marks at about 490 BC, Zeno is born; about 1350, Oresme proves that the harmonic series has no sum; 1734 and 1735, Euler finds the constant 0.5772 and solves the Basel problem.")
def timeline(c):
    c.path([(-600 * S, 0), (1900 * S, 0)], color="ink", arrow="->")
    c.tick((0, 0), (0, 1))
    c.label((0, 0), "0", pos="below", size="scriptsize")
    for y, when, who in EVENTS:
        c.point((y * S, 0), color="accent", r=2.2)
        c.label((y * S, 0), when, pos="below", size="scriptsize", math=False)
        c.text((y * S, 0), who, pos="above", size="scriptsize", color="accent")
