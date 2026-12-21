"""G6, Chapter 2, fig:brc-opening. The map z -> z^3 near 0.

On the left the unit disc in z is cut into three sectors by the rays at angles 0, 2 pi/3 and 4 pi/3; on the right
the unit disc in w with the ray of positive reals, the image of the three cuts. The point w = 0.5 e^(i pi/4) has the
three preimages w^(1/3) e^(2 pi i k/3), one in each sector. The circle |w| = 0.5 run once counterclockwise from w
lifts to three arcs of the circle |z| = 0.5^(1/3), each a third of a turn, from each preimage to the next. The program
checks that the preimages cube to w, that there is one in each sector, and that each arc ends at the next one.
"""

import cmath
import math

from mhb.figlib import FULL, figure

W = 0.5 * cmath.exp(1j * math.pi / 4)
R = abs(W) ** (1 / 3)
PRE = [R * cmath.exp(1j * (cmath.phase(W) / 3 + 2 * math.pi * k / 3)) for k in range(3)]
for k, z in enumerate(PRE):
    assert abs(z ** 3 - W) < 1e-12
    assert 2 * math.pi * k / 3 < cmath.phase(z) % (2 * math.pi) < 2 * math.pi * (k + 1) / 3
    end = z * cmath.exp(2j * math.pi / 3)          # the end of the lift of the loop from z
    assert abs(end - PRE[(k + 1) % 3]) < 1e-12
SHIFT = 2.9                                        # the centre of the w disc

ALT = ("Two unit discs. The left disc is cut into three equal sectors by three rays from the centre, and has one marked "
       "point in each sector, all at the same distance from the centre, with arrows along a circle carrying each point "
       "to the next. An arrow labelled z cubed goes to the right disc, which has one ray from the centre to the right, "
       "one marked point w and a small circle through w round the centre.")


@figure("g6-brc-opening", size=(FULL * 0.62, 1.55), alt=ALT)
def plot(ax):
    for c in (0, SHIFT):
        ax.circle((c, 0), 1, color="muted", width=0.6)
        ax.point((c, 0), r=1.3)
    for k in range(3):
        a = 2 * math.pi * k / 3
        ax.segment((0, 0), (math.cos(a), math.sin(a)), color="muted", width=0.6, dash="dashed")
    ax.segment((SHIFT, 0), (SHIFT + 1, 0), color="muted", width=0.6, dash="dashed")
    for k, z in enumerate(PRE):
        a0 = math.degrees(cmath.phase(z)) + 8
        ax.arc((0, 0), R, a0, a0 + 104, color="accent", width=1.0, arrow="->")
        ax.point((z.real, z.imag), r=1.9)
    ax.label((PRE[0].real, PRE[0].imag), "z", pos="below right", size="footnotesize")
    a0 = math.degrees(cmath.phase(W)) + 12
    ax.arc((SHIFT, 0), abs(W), a0, a0 + 336, color="accent", width=1.0, arrow="->")
    ax.point((SHIFT + W.real, W.imag), r=1.9)
    ax.label((SHIFT + W.real, W.imag), "w", pos="above right", size="footnotesize")
    ax.arrow((1.25, 0.15), (1.65, 0.15), width=0.7)
    ax.label((1.45, 0.15), r"z^3", pos="above", size="footnotesize")
