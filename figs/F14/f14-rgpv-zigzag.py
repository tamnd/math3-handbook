"""F14, Chapter 6, fig:rgpv-zigzag. The two zigzag equations of an object X and its left dual X^*.

The program checks the types of the turns: a turn at the top goes to X ⊗ X^*, and a turn at the bottom starts from
X^* ⊗ X.
"""

from mhb.figlib import FULL, figure

from _rigid14 import H, HIGH, LOW, TOP, bent, places, zigzag_types
from _strings14 import strand

PAIRS = [(("X", "X^*", "X"), "right"), (("X^*", "X", "X^*"), "left")]
for names, enters in PAIRS:
    zigzag_types(names, enters)

ALT = ("Two equations between pictures. In the first one a strand X comes from above on the right, turns up at ev, goes "
       "up as X star, turns down at coev and leaves below on the left as X. It is equal to a straight strand X. The "
       "second one is the mirror image: a strand X star comes from above on the left, turns up at ev, goes up as X, "
       "turns down at coev and leaves below on the right as X star. It is equal to a straight strand X star.")


@figure("f14-rgpv-zigzag", size=(FULL, 2.0), alt=ALT)
def zigzag(a):
    for x0, (names, enters) in zip((0.0, 6.2), PAIRS):
        xs = places(3, x0)
        strand(a, bent(xs, enters))
        for x, name in zip(xs, names):
            a.label((x, TOP / 2), name, pos="right", size="small")
        ev = (xs[0] + xs[1]) / 2 if enters == "left" else (xs[1] + xs[2]) / 2
        coev = xs[0] + xs[2] - ev
        a.label((ev, LOW - H), r"\operatorname{ev}", pos="below", size="small")
        a.label((coev, HIGH + H), r"\operatorname{coev}", pos="above", size="small")
        a.label((x0 + 3.6, TOP / 2), "=", pos="center", size="small")
        strand(a, [(x0 + 4.4, TOP), (x0 + 4.4, 0.0)])
        a.label((x0 + 4.4, TOP / 2), names[0], pos="right", size="small")
