"""S4, Chapter 10, fig:kgl-balance. A pan balance stays level: a bag of flour of 1 kg on the left pan, and five weights
of 200 g on the right pan. So 1 kg is 1000 g.

Method: the balance comes from school.balance() with tilt 0; the code checks that the five weights make 1000 g.
"""

from mhb.figlib import WIDE, figure
from mhb.figlib.school import balance, kid

RIGHT = [200] * 5
assert sum(RIGHT) == 1000


@figure("s4-kgl-balance", size=(WIDE, 1.9), alt="A pan balance that is level. On the left pan is a bag of 1 kilogram. On the right pan are five weights of 200 grams.")
def balance_kg(c):
    kid(c, "normalsize")
    balance(c, ["1\\,\\text{kg}"], [f"{g}\\,\\text{{g}}" for g in RIGHT], tilt=0.0, box=0.78)
