"""G2, Chapter 4, fig:wpg-opening. A pattern of the group p4g with its symmetries.

The program builds p4g from a rotation by a quarter turn and a glide reflection, maps one flag by the group, and
computes the mirror lines, the glide axes that are not mirrors, and the rotation centres. It checks that the mirrors
run in the two diagonal directions, that the glide axes include horizontal and vertical lines, and that no centre of
a quarter turn lies on a mirror while each centre of a half turn does.
"""

import numpy as np

from wpgkit import draw_copies, motif_for, wallpaper

from mhb.figlib import figure

G = wallpaper("p4g")
MOTIF, R = motif_for(G)
WINDOW = (0.0, 2.0, 0.0, 2.0)
MIRRORS, GLIDES = G.axes()
CENTRES = G.centres()

mirror_dirs = {round(float(np.degrees(np.arctan2(d[1], d[0]))) % 180) for _, d in MIRRORS}
glide_dirs = {round(float(np.degrees(np.arctan2(d[1], d[0]))) % 180) for _, d in GLIDES}
assert mirror_dirs == {45, 135}
assert {0, 90} <= glide_dirs
for p, k in CENTRES.items():
    assert G.has_mirror_through(np.array(p)) == (k == 2), (p, k)

ALT = ("A square wallpaper pattern of coloured flags and grey mirror-image flags. Solid coloured diagonal lines mark "
       "the mirrors. Dashed coloured lines mark glide axes, horizontal, vertical and diagonal. Large dots mark the "
       "centres of quarter turns, which lie off the mirrors; small open dots mark the centres of half turns, where "
       "two mirrors cross.")


@figure("g2-wpg-opening", size=(3.2, 3.2), alt=ALT)
def opening(c):
    c.view(*WINDOW)
    draw_copies(c, G.copies(MOTIF, WINDOW), light=0.15)
    for p, d in MIRRORS:
        c.line(p, p + d, color="accent", width=1.1)
    for p, d in GLIDES:
        c.line(p, p + d, color="accent", width=0.8, dash="dashed")
    for p, k in CENTRES.items():
        if not (WINDOW[0] - 1e-9 <= p[0] <= WINDOW[1] + 1e-9 and WINDOW[2] - 1e-9 <= p[1] <= WINDOW[3] + 1e-9):
            continue
        if k == 4:
            c.point(p, r=2.6)
        else:
            c.point(p, r=1.8, hollow=True)
