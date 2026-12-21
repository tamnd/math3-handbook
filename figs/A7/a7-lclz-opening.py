"""A7, Chapter 2, fig:lclz-opening. The ring Z/6 and its localization at the powers of 2, with one point cut away.

Top row: the six elements of Z/6. Bottom row: the three elements of Z/6[1/2], each joined to the elements that map to
it. Right: the two points of Spec Z/6, with the point (2) cut away. The program checks that inverting 2 kills exactly
the elements 0 and 3, that the classes are the residues mod 3, and that 2 is a unit in Z/3.
"""

from mhb.figlib import WIDE, figure, tint

S = {1, 2, 4}
assert all((s * t) % 6 in S for s in S for t in S)
KERNEL = {a for a in range(6) if any((s * a) % 6 == 0 for s in S)}
assert KERNEL == {0, 3}
CLASS = {a: a % 3 for a in range(6)}
assert all((CLASS[a] == CLASS[b]) == ((a - b) % 6 in KERNEL) for a in range(6) for b in range(6))
assert (2 * 2) % 3 == 1   # 1/2 = 2 in Z/3

ALT = ("Left: a top row of six dots labeled 0 to 5, the ring Z/6, and a bottom row of three dots labeled 0, 1, 2, the "
       "ring Z/6 with 2 inverted. Lines join 0 and 3 to 0, 1 and 4 to 1, 2 and 5 to 2. Right: two dots labeled (2) and "
       "(3), the points of Spec Z/6; the dot (2) is hollow and crossed out, and only (3) is left.")

COL = "accent"


@figure("a7-lclz-opening", size=(WIDE, 1.6), alt=ALT)
def opening(c):
    top = {a: (0.6 * a, 1.0) for a in range(6)}
    bot = {b: (0.75 + 0.75 * b, 0.0) for b in range(3)}
    for a, p in top.items():
        c.segment(p, bot[CLASS[a]], color=tint(COL, 0.55), width=0.6)
    for a, p in top.items():
        c.point(p, str(a), pos="above", color=COL)
    for b, p in bot.items():
        c.point(p, str(b), pos="below", color=COL)
    c.label((3.3, 1.0), r"\mathbb{Z}/6", pos="right", size="footnotesize")
    c.label((2.4, 0.0), r"\mathbb{Z}/6[\tfrac12] \cong \mathbb{Z}/3", pos="right", size="footnotesize")
    c.label((4.6, 1.15), r"\operatorname{Spec}\mathbb{Z}/6", pos="center", size="footnotesize")
    c.point((4.2, 0.5), "(2)", pos="below", color=COL, hollow=True)
    c.segment((4.11, 0.41), (4.29, 0.59), color="ink", width=0.6)
    c.segment((4.11, 0.59), (4.29, 0.41), color="ink", width=0.6)
    c.point((5.0, 0.5), "(3)", pos="below", color=COL)
