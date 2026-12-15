"""S9, Chapter 2, fig:eqr-add-same. The non-example: adding 2 cups to both terms of 2 : 3 gives 4 : 5, a different
mix. Strips of one length for one jug: (a) squash is 2/5 of the drink for 2 : 3; (b) squash is 4/9 of the drink
for 4 : 5. The tinted part is longer in (b), so the drink is stronger."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from mhb.figlib import school as s

L = 9.0
MIXES = [(2, 3), (4, 5)]


@figure("s9-eqr-add-same", size=(FULL, 1.45), alt="Two strips of the same length. The first has 2 of 5 parts tinted, the second has 4 of 9 parts tinted, and its tinted part is longer.")
def add_same(c):
    for r, (sq, wa) in enumerate(MIXES):
        y = -r * 1.1
        s.fraction_strip(c, sq + wa, sq, at=(0, y), length=L, h=0.55, label=False)
        c.text((-0.2, y + 0.275), f"{sq} : {wa}", pos="left", size="normalsize")
        c.label((L, y + 0.275), rf"\tfrac{{{sq}}}{{{sq + wa}}}\ \text{{squash}}", pos="right", size="normalsize", gap=5)
    f0, f1 = (Fraction(a, a + b) for a, b in MIXES)
    assert f1 > f0
    c.path([(L * float(f0), 0.75), (L * float(f0), -1.2)], color="accent", width=0.8, dash="dashed")
