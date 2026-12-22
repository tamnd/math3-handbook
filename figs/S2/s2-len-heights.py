"""S2, Chapter 9, fig:len-heights. Ben is 131 cm tall and Kim is 118 cm tall. They stand next to each other; a dashed line goes from the top of Kim's head to Ben, and a brace shows the difference ?.

Method: child() of the kit for each, with the scale s set so that the height of the figure (1.17 s) is in proportion to 131 and 118; brace() on the right of Ben between the two heights. The code checks the difference 13.
"""
from mhb.figlib import HALF, figure
from mhb.figlib.school import kid

from s2kit import check, child

BEN, KIM = 131, 118
U = 0.02


ALT = ("Ben, in a cap, and Kim, with a bow, stand side by side on the floor, with Ben 131 cm and Kim 118 cm written "
       "under them. Ben is taller; dashed lines go across from the top of each head, and a brace with a question "
       "mark on Ben's left marks the gap between them.")


@figure("s2-len-heights", size=(HALF, 2.4), alt=ALT)
def heights(c):
    kid(c)
    check("difference", BEN - KIM, 13)
    hb, hk = BEN * U, KIM * U
    child(c, 0, 0, "Ben", s=hb / 1.17, label=False)
    child(c, 1.6, 0, "Kim", s=hk / 1.17, label=False)
    c.segment((-0.9, 0), (2.5, 0), color="ink", width=0.6)
    c.segment((-0.6, hb), (0.6, hb), color="muted", width=0.5, dash="dashed")
    c.segment((-0.6, hk), (2.2, hk), color="muted", width=0.5, dash="dashed")
    c.brace((-0.6, hk), (-0.6, hb), "?", math=False)
    c.text((0, -0.3), f"Ben {BEN} cm", size="normalsize")
    c.text((1.6, -0.3), f"Kim {KIM} cm", size="normalsize")
