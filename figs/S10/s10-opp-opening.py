"""S10, Chapter 2, fig:opp-opening. Mai walks 3 km east from a bus stop and Leo walks 3 km west. With east as the
positive side, Mai is at 3 and Leo at -3: two numbers at the same distance from 0, on the two sides."""

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line
from s10kit_opp import from_zero

U = 0.55
MAI, LEO = 3, -3


@figure("s10-opp-opening", size=(FULL, 1.7), alt="A road as a number line in kilometres from -4 to 4, with the bus stop at 0, Leo at -3 and Mai at 3. Braces under the line show that each is 3 km from the stop.")
def opening(c):
    assert MAI == -LEO
    X = signed_line(c, -4, 4, unit=U)
    dot(c, X, 0, label=r"\text{bus stop}", color="ink")
    dot(c, X, LEO, label=r"\text{Leo}")
    dot(c, X, MAI, label=r"\text{Mai}")
    from_zero(c, X, LEO, label=r"3\text{ km}", depth=0.45)
    from_zero(c, X, MAI, label=r"3\text{ km}", depth=0.45)
    c.text((X(4.6), 0.25), "east", pos="above left", size="footnotesize")
    c.text((X(-4.6), 0.25), "west", pos="above right", size="footnotesize")
