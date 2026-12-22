"""C6, Chapter 2, fig:smpl-folding. The heard frequency against the played frequency at 8000 samples a second.

The heard frequency of nu is r or 8 - r, where r in [0, 8) is the rest of nu modulo 8 (in kHz). The program checks
that 7 kHz gives 1 kHz, that every value is in [0, 4], and that the cosine samples of nu and of its value agree.
"""

import math

from mhb.figlib import figure

F = 8.0


def fold(nu):
    r = nu % F
    return F - r if r > F / 2 else r


assert fold(7.0) == 1.0 and fold(4.0) == 4.0 and fold(8.0) == 0.0
for j in range(161):
    nu = j / 10
    assert 0 <= fold(nu) <= F / 2
    assert all(abs(math.cos(2 * math.pi * nu * n / F) - math.cos(2 * math.pi * fold(nu) * n / F)) < 1e-9
               for n in range(30))

ALT = ("A graph with the played frequency from 0 to 16 kilohertz across and the heard frequency from 0 to 4 kilohertz "
       "up. The line is a zigzag: it goes up from 0 to 4 at 4, down to 0 at 8, up to 4 at 12 and down to 0 at 16. "
       "The point at 7 across and 1 up is marked.")


@figure("c6-smpl-folding", size=(4.6, 1.8), aspect="auto", alt=ALT)
def folding(c):
    c.axes(0, 16, 0, 4, xlabel=r"\nu \;(\mathrm{kHz})", ylabel=r"\text{heard}\;(\mathrm{kHz})",
           xticks=[0, 4, 7, 8, 12, 16], xticklabels=["0", "4", "7", "8", "12", "16"], yticks=[1, 4], over=0.5, zero="")
    for x in (4, 12):
        c.helper((x, 0), (x, 4))
    c.helper((0, 4), (16, 4))
    c.helper((7, 0), (7, 1))
    c.helper((0, 1), (7, 1))
    c.polyline([(0, 0), (4, 4), (8, 0), (12, 4), (16, 0)], color="accent", width=1.2)
    c.point((7, 1), r=2.0)
