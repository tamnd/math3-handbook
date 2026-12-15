"""S9, Chapter 3, fig:urt-tap. A tap fills a tank at 4 litres per minute: the tank after 0, 1, 2 and 3 minutes holds
0, 4, 8 and 12 litres. Each minute adds the same 4 litres, so the rate is the same in every minute."""

from mhb.figlib import FULL, figure
from s9kit_urt import tank

RATE, MINUTES, TOP = 4, [0, 1, 2, 3], 12


@figure("s9-urt-tap", size=(FULL, 1.55), alt="Four tanks side by side after 0, 1, 2 and 3 minutes, filled with 0, 4, 8 and 12 litres of water.")
def tap(c):
    for i, t in enumerate(MINUTES):
        x = i * 2.2
        litres = RATE * t
        tank(c, at=(x, 0), full=litres, top=TOP)
        c.text((x + 0.5, -0.3), f"{t} min", pos="center", size="small")
        c.label((x + 0.5, 1.6 * litres / TOP), f"{litres}\\ \\text{{L}}", pos="above", size="small", gap=2)
        if i:
            c.arrow((x - 1.0, 1.0), (x - 0.2, 1.0), color="accent")
            c.label((x - 0.6, 1.0), r"+4\ \text{L}", pos="above", size="small", color="accent")
    assert RATE * MINUTES[-1] == TOP
