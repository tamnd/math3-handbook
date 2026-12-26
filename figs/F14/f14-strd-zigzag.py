"""F14, Chapter 3, fig:strd-zigzag. The two zigzag equations of an adjunction L ⊣ R with L: C → D.

The category D is shaded. It lies on the left of each strand L and on the right of each strand R. The program checks
this at heights where the bent strand has three crossings.
"""

from mhb.figlib import FULL, figure

from _strings14 import frame, shade, strand, turn

TOP, X = 3.0, (0.6, 1.5, 2.4)                          # the height, and the places of the three pieces
LOW, HIGH, H = 1.0, 2.0, 0.55                          # the heights where the turns begin, and their size

BENT_L = [(X[0], TOP), (X[0], LOW)] + turn(X[0], X[1], LOW, -H) + turn(X[1], X[2], HIGH, H) + [(X[2], 0.0)]
BENT_R = [(3.0 - x, y) for x, y in BENT_L]


def side(kind, k):
    """The category on the left and on the right of the piece k, for a strand of the functor kind."""
    return ("D", "C") if kind == "L" else ("C", "D")


for pieces in ("LRL", "RLR"):                          # the pieces from left to right at the height TOP / 2
    for p, q in zip(pieces, pieces[1:]):
        assert side(p, 0)[1] == side(q, 0)[0]

ALT = ("Two equations between pictures. The first one: a strand L comes from above on the left, turns up at epsilon, goes "
       "up as R, turns down at eta and leaves below on the right as L. It is equal to a straight strand L, and the region "
       "on its left is shaded. The second one is the mirror image: a strand R comes from above on the right, turns up at "
       "epsilon, turns down at eta and leaves below on the left. It is equal to a straight strand R, and the region on "
       "its right is shaded.")


@figure("f14-strd-zigzag", size=(FULL, 2.1), alt=ALT)
def zigzag(a):
    def pair(x0, kind):
        left = kind == "L"
        bent = [(x0 + x, y) for x, y in (BENT_L if left else BENT_R)]
        s = x0 + 4.0
        for pts, x in ((bent, x0), (([(s + 0.6, TOP), (s + 0.6, 0.0)]), s)):
            wide = 3.0 if x == x0 else 1.2
            edge = x if left else x + wide
            shade(a, [(edge, TOP)] + pts + [(edge, 0.0)])
            strand(a, pts)
            frame(a, x, 0.0, x + wide, TOP)
        a.label((x0 + 3.5, TOP / 2), "=", pos="center", size="small")
        places = [x0 + v for v in X]
        names = "LRL" if left else "RLR"
        for x, name in zip(places, names):
            a.label((x, TOP / 2), name, pos="right", size="small")
        a.label((s + 0.6, TOP / 2), kind, pos="right", size="small")
        eps, eta = (0, 1) if left else (1, 0)
        a.label(((places[eps] + places[eps + 1]) / 2, LOW - H), r"\varepsilon", pos="below", size="small")
        a.label(((places[eta] + places[eta + 1]) / 2, HIGH + H), r"\eta", pos="above", size="small")
    pair(0.0, "L")
    pair(6.2, "R")
