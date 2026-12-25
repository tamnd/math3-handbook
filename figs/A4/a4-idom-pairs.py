"""A4, Chapter 3, fig:idom-pairs. The pairs (a, b) of a fraction a/b, in Z and in Z/6.

Left: the pairs of integers with b != 0, drawn as the points (b, a). The pairs equivalent to (1, 2), with ad = bc,
lie on the line a = b/2 through 0. Right: the pairs (a, b) of Z/6 with b != 0, with a in the rows and b in the columns.
The pairs related to (3, 3) are filled: (1, 1) and (3, 1) are among them, but (1, 1) and (3, 1) are not related, so
the relation is not transitive. The program checks both facts.
"""

from mhb.figlib import FULL, figure, style, tint

R = 6
LEFT = [(a, b) for a in range(-3, 4) for b in range(-R, R + 1) if b != 0]
HALF_CLASS = [(a, b) for a, b in LEFT if a * 2 == b * 1]
assert HALF_CLASS == [(-3, -6), (-2, -4), (-1, -2), (1, 2), (2, 4), (3, 6)]


def rel6(p, q):
    (a, b), (c, d) = p, q
    return (a * d - b * c) % 6 == 0


PAIRS6 = [(a, b) for a in range(6) for b in range(1, 6)]
NEAR = [p for p in PAIRS6 if rel6(p, (3, 3))]
assert (1, 1) in NEAR and (3, 1) in NEAR and not rel6((1, 1), (3, 1))
assert NEAR == [p for p in PAIRS6 if (p[0] - p[1]) % 2 == 0]

ALT = ("Two panels. Left: a grid of dots for the pairs of integers (a, b) with b not 0, with b across and a up. Six "
       "dots on a line through the origin are marked: (1, 2), (2, 4), (3, 6) and their negatives, the class of one "
       "half. Right: a six by five grid of cells for the pairs (a, b) of Z/6 with b from 1 to 5. The cells with a - "
       "b even are filled; these are the pairs related to (3, 3). The cells (1, 1), (3, 1) and (3, 3) are ringed, "
       "and a crossed dashed curve joins the first two, since they are not related to each other.")


@figure("a4-idom-pairs", size=(FULL, 2.4), panels=2, ratios=(1.25, 1), share=False, alt=ALT)
def pairs(L, Rp):
    s = 0.36
    L.path([(-R * s - 0.2, 0), (R * s + 0.3, 0)], color="muted", width=style.AXIS, arrow="->")
    L.path([(0, -3 * s - 0.2), (0, 3 * s + 0.3)], color="muted", width=style.AXIS, arrow="->")
    L.label((R * s + 0.3, 0), "b", pos="below", size="footnotesize", color="muted")
    L.label((0, 3 * s + 0.3), "a", pos="left", size="footnotesize", color="muted")
    L.segment((-R * s - 0.1, (-R - 0.2) / 2 * s), (R * s + 0.1, (R + 0.2) / 2 * s), color="accent",
              width=style.CTRL, dash="dashed")
    for a, b in LEFT:
        on = (a, b) in HALF_CLASS
        L.point((b * s, a * s), color="accent" if on else "ink", r=2.4 if on else 1.1)
    L.label((2 * s, 1 * s), "(1, 2)", pos="above left", size="scriptsize", math=False, color="accent", halo=True)
    L.label((4 * s, 2 * s), "(2, 4)", pos="above left", size="scriptsize", math=False, color="accent", halo=True)
    w = 0.42
    for a, b in PAIRS6:
        x, y = (b - 1) * w, a * w
        fill = tint("accent", 0.55) if (a, b) in NEAR else tint("ink", 0.95)
        Rp.path([(x, y), (x + w, y), (x + w, y + w), (x, y + w)], closed=True, color="white", width=0.6, fill=fill)
    for a, b in [(1, 1), (3, 1), (3, 3)]:
        Rp.circle(((b - 1) * w + w / 2, a * w + w / 2), w * 0.42, color="ink", width=style.VECTOR)
    for a in range(6):
        Rp.label((-0.02, a * w + w / 2), str(a), pos="left", size="scriptsize")
    for b in range(1, 6):
        Rp.label(((b - 1) * w + w / 2, -0.02), str(b), pos="below", size="scriptsize")
    Rp.label((-0.25, 6 * w), "a", pos="left", size="footnotesize", color="muted")
    Rp.label((5 * w + 0.05, -0.02), "b", pos="below right", size="footnotesize", color="muted")
    p, q = (w / 2, 1.92 * w), (w / 2, 3.08 * w)
    Rp.path([p, (0.75 * w, 2.5 * w), q], color="ink", width=style.CTRL, dash="dashed", smooth=True)
    Rp.label((0.36 * w, 2.5 * w), r"\not\sim", pos="center", size="footnotesize", color="ink", halo=True)
