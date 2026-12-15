"""D1, Chapter 5, fig:ie-hats. The nine ways to return four hats so that nobody gets their own hat.

Each small panel has the owners 1 to 4 on top and the hats 1 to 4 below, with a line from owner i to the hat that
owner gets; the word under the panel lists the hats of owners 1 to 4. The method: the program lists all 24
permutations of [4] in lexicographic order, keeps those with no fixed point, and checks that there are
D_4 = 4! (1 - 1 + 1/2 - 1/6 + 1/24) = 9 of them.
"""

from fractions import Fraction
from itertools import permutations
from math import factorial

from mhb.figlib import WIDE, figure, style

DER = [p for p in permutations(range(1, 5)) if all(p[i] != i + 1 for i in range(4))]
assert len(DER) == 9 == factorial(4) * sum(Fraction((-1) ** k, factorial(k)) for k in range(5))
assert DER[0] == (2, 1, 4, 3) and DER[-1] == (4, 3, 2, 1)

GX, GY = 0.95, 0.78        # between panels
S = 0.18                   # between two dots of a row
H = 0.38                   # between the two rows

ALT = ("Nine small panels in three rows. Each shows four dots for the owners above four dots for the hats, with a line "
       "from each owner to a hat that is not their own. The words under the panels read 2143, 2341, 2413, 3142, "
       "3412, 3421, 4123, 4312 and 4321.")


@figure("d1-derangements-hats", size=(WIDE, 2.5), alt=ALT)
def hats(c):
    for k, p in enumerate(DER):
        r, q = divmod(k, 3)
        x0, y0 = q * GX * 1.45, -r * GY
        for i in range(4):
            c.segment((x0 + i * S, y0), (x0 + (p[i] - 1) * S, y0 - H), color="accent", width=style.VECTOR)
        for i in range(4):
            c.point((x0 + i * S, y0), r=1.3)
            c.point((x0 + i * S, y0 - H), r=1.3, hollow=True)
        c.label((x0 + 1.5 * S, y0 - H - 0.14), "".join(map(str, p)), pos="center", size="footnotesize")
    c.text((-0.12, 0.0), "owners", pos="left", size="footnotesize")
    c.text((-0.12, -H), "hats", pos="left", size="footnotesize")
