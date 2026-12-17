"""A5, Chapter 2, fig:splf-v4. The four automorphisms sigma_{eps, eta} of Q(sqrt 2, sqrt 3) over Q.

A 2 by 2 grid: the column gives eps, the sign put on sqrt 2, and the row gives eta, the sign put on sqrt 3. Each cell
lists the images of sqrt 2, sqrt 3 and sqrt 6 = sqrt 2 sqrt 3. The program checks that sigma_{eps, eta} multiplies
sqrt 6 by eps eta, and that each map has order at most 2.
"""

import itertools
import math

from mhb.figlib import figure, tint

for e, t in itertools.product((1, -1), repeat=2):
    assert abs((e * math.sqrt(2)) * (t * math.sqrt(3)) - e * t * math.sqrt(6)) < 1e-12
    assert e * e == 1 and t * t == 1

ALT = ("A 2 by 2 grid of cells. Columns: root 2 goes to root 2, root 2 goes to minus root 2. Rows: root 3 goes to "
       "root 3, root 3 goes to minus root 3. Top left, the identity: root 2, root 3, root 6 fixed. Top right: minus "
       "root 2, root 3, minus root 6. Bottom left: root 2, minus root 3, minus root 6. Bottom right: minus root 2, "
       "minus root 3, root 6.")


def sgn(s, x):
    return (r"" if s > 0 else r"-") + x


@figure("a5-splf-v4", size=(4.6, 2.3), alt=ALT)
def grid(c):
    W, H = 2.2, 1.3
    for j, e in enumerate((1, -1)):
        c.label((j * W + W / 2, 2 * H), rf"\epsilon = {e}", pos="above", size="footnotesize", gap=3)
    for i, t in enumerate((1, -1)):
        y = H * (1 - i)
        c.label((0, y + H / 2), rf"\eta = {t}", pos="left", size="footnotesize", gap=4)
        for j, e in enumerate((1, -1)):
            x = j * W
            fill = "white" if (e, t) == (1, 1) else tint("accent", 0.85)
            c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], fill=fill, color="ink", width=0.6)
            name = r"\mathrm{id}" if (e, t) == (1, 1) else rf"\sigma_{{{e}, {t}}}"
            c.label((x + W / 2, y + H - 0.25), name, pos="center", color="accent")
            lines = [rf"\sqrt 2 \mapsto {sgn(e, r'\sqrt 2')}", rf"\sqrt 3 \mapsto {sgn(t, r'\sqrt 3')}",
                     rf"\sqrt 6 \mapsto {sgn(e * t, r'\sqrt 6')}"]
            for k, ln in enumerate(lines):
                c.label((x + W / 2, y + H - 0.58 - 0.27 * k), ln, pos="center", size="footnotesize")
