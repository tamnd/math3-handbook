"""A9, Chapter 10, fig:pbw-opening. The symmetric algebra and the enveloping algebra as quotients of the tensor algebra.

The program lists the monomials f^a h^b e^c of degree 0 to 3 for sl_2 and checks their numbers 1, 3, 6, 10.
"""

from itertools import combinations_with_replacement

from mhb.figlib import FULL, figure, tint

COUNT = [len(list(combinations_with_replacement("fhe", p))) for p in range(4)]
assert COUNT == [1, 3, 6, 10]

ALT = ("A box T(L) at the top with two arrows down. The left arrow, xy = yx, goes to a box S(L). The right arrow, "
       "xy = yx + [x, y], goes to a box U(L). Under each box four bars show 1, 3, 6 and 10 monomials for the degrees "
       "0 to 3.")


def box(c, x, y, w, tex, strong=False):
    c.rounded_rect(x - w / 2, y - 0.17, x + w / 2, y + 0.17, 0.05, fill=tint("accent", 0.8 if strong else 0.94),
                   color="accent", width=0.6)
    c.label((x, y), tex, pos="center", size="footnotesize")


def bars(c, x, y):
    w = 0.3
    for p, n in enumerate(COUNT):
        a = x + (p - 2) * 0.42 + 0.06
        c.polygon([(a, y), (a + w, y), (a + w, y + 0.05 * n), (a, y + 0.05 * n)], fill=tint("accent", 0.6),
                  color="accent", width=0.4)
        c.label((a + w / 2, y + 0.05 * n), str(n), pos="above", size="footnotesize")
        c.label((a + w / 2, y - 0.02), str(p), pos="below", size="footnotesize", color="muted")


@figure("a9-pbw-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    X = 1.45
    box(c, 0, 2.3, 0.9, "T(L)")
    for x, rel, name, side in ((-X, r"xy = yx", "S(L)", "left"), (X, r"xy = yx + [x, y]", "U(L)", "right")):
        s = 1 if x > 0 else -1
        c.arrow((s * 0.3, 2.1), (x - s * 0.1, 1.55), color="ink", width=0.7)
        c.label((s * 0.95, 1.9), rel, pos=side, size="footnotesize")
        box(c, x, 1.35, 0.9, name, strong=x > 0)
        bars(c, x, 0.2)
    c.text((0, 0.55), "monomials", size="footnotesize", color="muted")
    c.text((0, 0.08), "degree", size="footnotesize", color="muted")
