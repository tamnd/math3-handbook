"""F5, Chapter 11, fig:tdeg-productive. A productive set Y with a c.e. set W_e inside it and the number p(e).

The box is N, the large oval is Y, the small oval inside it is W_e, and the dot p(e) lies in Y outside W_e. The
figure draws the definition and has no numbers.
"""

import math

from mhb.figlib import FULL, figure, tint

ALT = ("A box labelled N holds a large oval labelled Y. Inside Y is a smaller oval labelled W_e. A dot labelled "
       "p(e) lies inside Y but outside W_e. Beside the box: W_e inside Y gives p(e) in Y minus W_e.")


def oval(cx, cy, rx, ry, n=72):
    return [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]


@figure("f5-tdeg-productive", size=(FULL * 0.6, 1.7), alt=ALT)
def productive(c):
    c.view(-0.2, 6.6, -0.2, 2.6)
    c.polygon([(0, 0), (4.2, 0), (4.2, 2.4), (0, 2.4)], color="ink", width=0.5)
    c.label((0.1, 2.3), r"\mathbb{N}", pos="below right")
    c.polygon(oval(2.3, 1.15, 1.6, 0.9), fill=tint("accent", 0.85), color="accent", width=0.6)
    c.label((3.5, 1.35), "Y", pos="center", color="accent")
    c.polygon(oval(1.8, 1.15, 0.75, 0.5), fill="white", color="ink", width=0.5)
    c.label((1.8, 1.15), "W_e", pos="center")
    c.point((3.2, 0.9), color="ink", r=2.0)
    c.label((3.2, 0.9), "p(e)", pos="below", size="footnotesize")
    c.label((4.4, 1.5), r"W_e \subseteq Y", pos="right", size="footnotesize")
    c.label((4.4, 0.9), r"\Rightarrow p(e) \in Y \setminus W_e", pos="right", size="footnotesize")
