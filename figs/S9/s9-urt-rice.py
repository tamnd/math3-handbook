"""S9, Chapter 3, fig:urt-rice. Three bags of rice: 1 kg for 18, 2.5 kg for 40 and 4 kg for 60. The bars show the
price of 1 kg in each bag, computed from the bags: 18, 16 and 15. The biggest bag has the lowest unit price."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from mhb.figlib import tint

BAGS = [("1", 18), ("2.5", 40), ("4", 60)]
SX, SY = 1.6, 0.075


@figure("s9-urt-rice", size=(FULL, 1.9), alt="A bar chart of the price of 1 kg of rice for three bags: 18 for the bag of 1 kg, 16 for the bag of 2.5 kg and 15 for the bag of 4 kg.")
def rice(c):
    units = [Fraction(p) / Fraction(m) for m, p in BAGS]
    assert units == [18, 16, 15]
    for j in range(0, 21, 5):
        c.path([(-0.2, j * SY), (len(BAGS) * SX, j * SY)], color="light", width=0.4, layer=0)
        c.label((-0.2, j * SY), str(j), pos="left", size="footnotesize", gap=2)
    for i, ((m, p), u) in enumerate(zip(BAGS, units)):
        x = 0.3 + i * SX
        c.polygon([(x, 0), (x + 0.9, 0), (x + 0.9, float(u) * SY), (x, float(u) * SY)], color="ink", width=0.7,
                  fill=tint("accent", 0.7))
        c.label((x + 0.45, float(u) * SY), str(u), pos="above", size="small", gap=2)
        c.text((x + 0.45, -0.3), f"{m} kg for {p}", pos="center", size="small")
    c.path([(-0.2, 0), (len(BAGS) * SX, 0)], color="ink", width=0.6)
    c.text((-0.2, 22 * SY), "price of 1 kg", pos="right", size="small")
