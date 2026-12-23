"""G13, Chapter 12, fig:fop-map. The roads from this volume to G14, G19, G23 and X6."""

from mhb.figlib import FULL, figure, tint

ROADS = [("G14", "Cohomology of Schemes", "from Chapters 8 and 11"),
         ("G19", "Étale Cohomology", "from Sections 10.8 and 11.8"),
         ("G23", "Stacks and Moduli", "from Sections 11.8 and 12.7"),
         ("X6", "Condensed Mathematics", "from Sections 11.8 and 12.3")]
STEP, HALF = 1.25, 0.48
MID = STEP * (len(ROADS) - 1) / 2
ALT = ("A box with the text G13 Schemes at the left, and arrows from it to four boxes at the right. G14 Cohomology of "
       "Schemes starts from Chapters 8 and 11, G19 Étale Cohomology from Sections 10.8 and 11.8, G23 Stacks and Moduli "
       "from Sections 11.8 and 12.7, and X6 Condensed Mathematics from Sections 11.8 and 12.3.")


@figure("g13-fop-map", size=(FULL, 2.4), alt=ALT)
def roads(c):
    c.rounded_rect(0, MID - 0.6, 2.6, MID + 0.6, 0.15, color="accent", width=1.0, fill=tint("accent", 0.9))
    c.text((1.3, MID + 0.22), "G13", pos="center", color="accent")
    c.text((1.3, MID - 0.22), "Schemes", pos="center")
    for k, (code, title, start) in enumerate(ROADS):
        y = STEP * (len(ROADS) - 1 - k)
        c.arrow((2.7, MID + 0.1 * (y - MID)), (4.5, y), color="muted")
        c.rounded_rect(4.6, y - HALF, 12.6, y + HALF, 0.12, color="ink", width=0.7)
        c.text((4.8, y + 0.21), f"{code}  {title}", pos="right")
        c.text((4.8, y - 0.21), start, pos="right", color="muted")
