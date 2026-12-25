"""N6, Chapter 2, fig:salg-generated. The first classes of Borel sets of the line.

Open sets and closed sets lie in both the G-delta sets (countable intersections of open sets) and the F-sigma sets
(countable unions of closed sets). The irrationals are a G-delta set that is not an F-sigma set, and the rationals
an F-sigma set that is not a G-delta set (N3). Countable unions of G-delta sets, countable intersections of
F-sigma sets, and so on, all lie in the Borel sets, which is the smallest sigma-algebra that contains the open
sets.

The program checks that the boxes nest as the text says: the box of open and closed sets lies in both ovals.
"""

from mhb.figlib import FILL, FULL, figure, tint

BOREL = (0.0, 0.0, 10.0, 5.2)
GDELTA = (0.4, 0.4, 6.3, 4.0)
FSIGMA = (3.7, 0.4, 9.6, 4.0)
BOTH = (3.7, 0.4, 6.3, 4.0)      # the part that the two boxes share
CORE = (4.0, 0.8, 6.0, 3.6)


def inside(a, b):
    return b[0] <= a[0] and b[1] <= a[1] and a[2] <= b[2] and a[3] <= b[3]


assert BOTH == (*FSIGMA[:2], *GDELTA[2:])
assert inside(CORE, GDELTA) and inside(CORE, FSIGMA) and inside(GDELTA, BOREL) and inside(FSIGMA, BOREL)
ALT = ("A large rounded box labelled Borel sets. Inside it two overlapping boxes, G-delta sets on the left and "
       "F-sigma sets on the right. In the overlap a small box holds the open sets, such as (0, 1), and the closed "
       "sets, such as [0, 1]. The irrationals sit in the G-delta box only, the rationals in the F-sigma box only, "
       "and the outer box names countable unions of G-delta sets and countable intersections of F-sigma sets.")


@figure("n6-salg-generated", size=(FULL * 0.9, 2.5), aspect="equal", alt=ALT)
def generated(c):
    c.rounded_rect(*BOREL, 0.5, color="ink", width=0.6)
    c.rounded_rect(*GDELTA, 0.5, color="series1", width=0.8, fill=tint("series1", 0.9), layer=FILL)
    c.rounded_rect(*FSIGMA, 0.5, color="series2", width=0.8, fill=tint("series2", 0.9), layer=FILL)
    c.rounded_rect(*BOTH, 0.5, color=None, fill=tint("muted", 0.82), layer=FILL)
    c.rounded_rect(*GDELTA, 0.5, color="series1", width=0.8, layer=FILL)
    c.rounded_rect(*CORE, 0.3, color="ink", width=0.6, fill="white", layer=FILL)
    c.text((5.0, 4.75), "Borel sets", size="small")
    c.text((5.0, 4.35), r"also $G_{\delta\sigma}$, $F_{\sigma\delta}$, \dots", size="footnotesize")
    c.label((1.9, 3.5), r"G_\delta \text{ sets}", color="series1", size="small")
    c.label((8.1, 3.5), r"F_\sigma \text{ sets}", color="series2", size="small")
    c.text((5.0, 3.15), "open sets", size="footnotesize")
    c.label((5.0, 2.65), r"(0, 1)", size="footnotesize")
    c.text((5.0, 1.85), "closed sets", size="footnotesize")
    c.label((5.0, 1.35), r"[0, 1]", size="footnotesize")
    c.label((2.1, 2.0), r"\mathbb{R} \setminus \mathbb{Q}", size="small")
    c.label((7.9, 2.0), r"\mathbb{Q}", size="small")
