"""A2, Chapter 12, fig:wedge-symmetric. Symmetric powers grow without end; exterior powers stop at the dimension.

(a) The basis of the third symmetric power of F^3: the ten monomials x^a y^b z^c with a + b + c = 3, placed in a
triangle with x^3, y^3 and z^3 at the corners. (b) For F^3, the dimensions C(k + 2, 2) of the k-th symmetric power and
C(3, k) of the k-th exterior power, k = 0, ..., 5. The program counts the monomials and the subsets.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style, tint

MONO = [(a, b, 3 - a - b) for a in range(3, -1, -1) for b in range(3 - a, -1, -1)]
assert len(MONO) == 10 == math.comb(5, 2)
KS = range(6)
SYM = [sum(1 for _ in itertools.combinations_with_replacement(range(3), k)) for k in KS]
ALT_ = [sum(1 for _ in itertools.combinations(range(3), k)) for k in KS]
assert SYM == [1, 3, 6, 10, 15, 21] and ALT_ == [1, 3, 3, 1, 0, 0]


def mono(a, b, c):
    out = []
    for v, e in (("x", a), ("y", b), ("z", c)):
        if e == 1:
            out.append(v)
        elif e > 1:
            out.append(f"{v}^{e}")
    return " ".join(out)


ALT = ("Left: ten monomials of degree 3 in x, y, z arranged in a triangle: x cubed at the top, y cubed at the "
       "bottom left, z cubed at the bottom right, and the mixed monomials between them, x y z in the centre. Right: "
       "pairs of bars for k = 0 to 5. The symmetric bars grow 1, 3, 6, 10, 15, 21; the exterior bars are 1, 3, 3, 1, "
       "then 0 and 0.")


@figure("a2-wedge-symmetric", size=(FULL, 2.2), panels=2, share=False, aspect="auto", ratios=(0.8, 1.2), alt=ALT)
def symmetric(a, b):
    for x, y, z in MONO:
        # x^3 at the top; y grows to the left, z to the right.
        px, py = 0.5 * (z - y), 0.6 * x
        a.label((px, py), mono(x, y, z), pos="center", size="footnotesize")
    a.caption = r"basis of $S^3(F^3)$"
    b.segment((-0.6, 0), (5.6, 0), color="ink", width=style.AXIS)
    b.segment((-0.6, 0), (-0.6, 22), color="ink", width=style.AXIS)
    for y in (0, 5, 10, 15, 20):
        b.label((-0.6, y), str(y), pos="left", size="scriptsize")
    for k in KS:
        for dx, h, col in ((-0.2, SYM[k], tint("accent", 0.55)), (0.2, ALT_[k], tint("muted", 0.6))):
            if h:
                b.polygon([(k + dx - 0.17, 0), (k + dx + 0.17, 0), (k + dx + 0.17, h), (k + dx - 0.17, h)], fill=col,
                          color=None)
        b.label((k, 0), str(k), pos="below", size="scriptsize")
    b.label((-0.4, 19), r"\dim S^k(F^3)", pos="right", size="footnotesize", color="accent")
    b.label((-0.4, 15.5), r"\dim \Lambda^k(F^3)", pos="right", size="footnotesize", color="muted")
    b.caption = r"$\binom{k+2}{2}$ against $\binom{3}{k}$"
