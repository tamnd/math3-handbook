"""S2, Chapter 9, fig:len-metre. A metre stick stands next to Lan. The stick has ten parts of 10 centimetres, in two tints, with the marks 0, 50 and 100 cm; Lan is a little taller than the stick.

Method: stick_m() of s2len; child() of the kit, scaled so that her height is 1.2 times the stick (about 120 cm); labels on the left of the stick. The code checks that ten parts of 10 make 100.
"""
from mhb.figlib import HALF, figure
from mhb.figlib.school import kid

from s2kit import check, child
from s2len import stick_m

U = 0.03


ALT = ("A metre stick stands upright next to Lan, with 1 m written under it. The stick has 10 parts in two "
       "alternating tints and is marked 0 cm, 50 cm and 100 cm on its left; Lan's head reaches a little above the "
       "top of the stick.")


@figure("s2-len-metre", size=(HALF, 2.6), alt=ALT)
def metre(c):
    kid(c)
    check("metre", 10 * 10, 100)
    H = stick_m(c, 0, 0, U)
    for v in (0, 50, 100):
        c.segment((-0.08, v * U), (0, v * U), color="ink", width=0.6)
        c.label((-0.1, v * U), f"{v} cm", pos="left", size="normalsize", math=False)
    child(c, 1.6, 0, "Lan", s=1.2 * H / 1.17, label=False)
    c.text((1.6, -0.3), "Lan", size="large")
    c.text((0.15, -0.3), "1 m", size="large")
