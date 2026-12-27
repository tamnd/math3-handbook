"""C9, Chapter 5, fig:rsac-square-roots. The four square roots of 1 modulo N = 1019 * 1013.

A unit x is drawn at the point (x mod p, x mod q). The program asserts the four roots of 1, their coordinates, and
the last step of ex:rsac-factor-from-d: 695976 = (-1, 45) squares to 687826 = (1, -1).
"""

from mhb.figlib import figure, style, tint

P, Q = 1019, 1013
N = P * Q
ROOTS = [1, 687826, 344421, 1032246]
assert sorted(x for x in ROOTS if x * x % N == 1) == sorted(ROOTS)
assert [(x % P, x % Q) for x in ROOTS] == [(1, 1), (1, Q - 1), (P - 1, 1), (P - 1, Q - 1)]
assert (695976 % P, 695976 % Q) == (P - 1, 45)
assert 695976 ** 2 % N == 687826

ALT = ("A square whose horizontal side holds the residues modulo 1019 and whose vertical side holds the residues "
       "modulo 1013. The four square roots of 1 are dots near the four corners: 1 at the bottom left, 687826 at the "
       "top left, 344421 at the bottom right and 1032246 at the top right. An arrow goes from the point 695976 on "
       "the right edge near the bottom right corner to the root 687826 at the top left. Arrow marks on opposite "
       "edges show that they are glued.")


@figure("c9-rsac-square-roots", size=(4.2, 2.9), aspect="auto", alt=ALT)
def square_roots(c):
    c.view(-260, P + 260, -150, Q + 120)
    c.polygon([(0, 0), (P, 0), (P, Q), (0, Q)], fill=tint("accent", 0.92), color="muted", width=style.AXIS)
    # glued edges: one arrow mark on each pair of opposite edges
    for y in (0, Q):
        c.arrow((P / 2 - 40, y), (P / 2 + 40, y), color="muted", width=style.AXIS)
    for x in (0, P):
        c.arrow((x, Q / 2 - 40), (x, Q / 2 + 40), color="muted", width=style.AXIS)
    c.label((P / 2, -10), r"x \bmod 1019", pos="below", size="footnotesize", gap=6)
    c.label((-10, Q / 2), r"x \bmod 1013", pos="left", size="footnotesize", gap=6)
    pts = {1: (1, 1), 687826: (1, Q - 1), 344421: (P - 1, 1), 1032246: (P - 1, Q - 1)}
    where = {1: "below left", 687826: "above left", 344421: "below right", 1032246: "above right"}
    for x, p in pts.items():
        c.point(p, color="accent", r=2.2)
        c.label(p, str(x), pos=where[x], size="footnotesize", gap=4)
    c.point((P - 1, 45), color="ink")
    c.label((P - 1, 45), "695976", pos="right", size="footnotesize", gap=4)
    c.arrow((P - 30, 70), (40, Q - 40), color="ink", width=style.CTRL, dash="dashed")
    c.label((P / 2 + 30, Q / 2 + 10), r"x \mapsto x^2", pos="right", size="footnotesize", gap=6)
