"""P1, Chapter 2, fig:cp-conditioning-zoom. Conditioning on an event as a zoom into it.

(a) The 36 outcomes of a red die and a blue die, as a 6 by 6 grid. The event B, "the sum is at least 10", is shaded,
and the event A, "the red die shows 6", is outlined. (b) Only the six outcomes of B are left, each with probability
1/6; the three outcomes of A in B are in the accent colour. The program checks that B has 6 outcomes, A and B share 3,
and P(A | B) = 1/2.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style, tint

OUT = [(r, b) for r in range(1, 7) for b in range(1, 7)]
B = [(r, b) for r, b in OUT if r + b >= 10]
A = [(r, b) for r, b in OUT if r == 6]
AB = [w for w in B if w in A]
assert len(B) == 6 and len(AB) == 3 and Fraction(len(AB), len(B)) == Fraction(1, 2)

ALT = ("Two panels. On the left a 6 by 6 grid of squares, the red die across and the blue die up. The six squares "
       "in the top right corner with a sum of at least 10 are shaded, and the column of the red die 6 is outlined. "
       "On the right the six shaded squares alone, larger, each marked one sixth; the three in the column of red 6 "
       "are in the accent colour.")


def square(c, r, b, fill, edge="ink", width=style.GRID, g=0.06):
    c.polygon([(r - 1 + g, b - 1 + g), (r - g, b - 1 + g), (r - g, b - g), (r - 1 + g, b - g)], fill=fill,
              color=edge, width=width)


@figure("p1-conditioning-zoom", size=(FULL, 2.4), panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def zoom(a, z):
    for r, b in OUT:
        square(a, r, b, tint("accent", 0.6) if (r, b) in B else "white", edge="muted")
    a.polygon([(5, 0), (6, 0), (6, 6), (5, 6)], color="ink", width=style.CURVE)
    for k in range(1, 7):
        a.label((k - 0.5, 0), str(k), pos="below", size="footnotesize")
        a.label((0, k - 0.5), str(k), pos="left", size="footnotesize")
    a.text((3, -0.85), "red die", pos="below", size="footnotesize")
    a.text((0, 6.1), "blue die", pos="above", size="footnotesize")
    a.label((5.5, 6), "A", pos="above")
    a.label((3.6, 5.5), "B", pos="left", color="accent")
    a.caption = "all 36 outcomes"
    for r, b in B:
        on = (r, b) in A
        square(z, r, b, tint("accent", 0.35) if on else tint("accent", 0.85), edge="ink" if on else "muted",
               width=style.VECTOR if on else style.GRID, g=0.04)
        z.label((r - 0.5, b - 0.5), r"\tfrac16", pos="center", size="footnotesize")
    for k in range(4, 7):
        z.label((k - 0.5, 3), str(k), pos="below", size="footnotesize")
        z.label((3, k - 0.5), str(k), pos="left", size="footnotesize")
    z.text((4.5, 2.55), "red die", pos="below", size="footnotesize")
    z.text((3, 6.05), "blue die", pos="above", size="footnotesize")
    z.caption = r"only $B$ is left"
