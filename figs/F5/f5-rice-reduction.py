"""F5, Chapter 7, fig:rice-reduction. A many-one reduction as a map and as a decider.

Left, two copies of N, each with a disc for the set: f sends the three points of A into B, two of them to one point,
and the two points outside A to points outside B. Right, the decider for A of prop:rice-down: x goes into f, f(x)
goes into a decider for B, and its answer is the answer for x. The program checks that the drawn map respects the
sets, x in A exactly when f(x) in B, and that it is not one-one, as a many-one reduction may be.
"""

from f5kit import box

from mhb.figlib import FULL, figure, tint

LEFT = {"a1": (0.55, 0.45, True), "a2": (0.85, 0.05, True), "a3": (0.45, -0.3, True),
        "n1": (0.5, -0.95, False), "n2": (1.15, -0.75, False)}
RIGHT = {"b1": (3.05, 0.3, True), "b2": (3.25, -0.25, True), "m1": (3.3, -0.95, False), "m2": (2.75, -0.8, False)}
F = {"a1": "b1", "a2": "b1", "a3": "b2", "n1": "m1", "n2": "m2"}
assert all(LEFT[x][2] == RIGHT[F[x]][2] for x in F)
assert len(set(F.values())) < len(F)

ALT = ("Left, two rectangles labelled N, each holding a disc, A in the first and B in the second. Arrows marked f go "
       "from three points of A to two points of B, two of them to the same point, and from two points outside A to "
       "two points outside B. Right, a diagram: x enters a box f, the output f(x) enters a box decider for B, which "
       "answers yes or no; a frame around both boxes is marked decider for A.")


@figure("f5-rice-reduction", size=(FULL, 1.9), alt=ALT)
def reduction(c):
    c.view(-0.1, 8.7, -1.35, 1.0)
    for x0, (cx, cy), name in ((0.0, (0.7, 0.1), "A"), (2.3, (3.1, 0.05), "B")):
        c.path([(x0, -1.25), (x0 + 1.6, -1.25), (x0 + 1.6, 0.9), (x0, 0.9)], closed=True, color="muted", width=0.5)
        c.label((x0 + 1.55, 0.85), r"\mathbb{N}", pos="below left", size="footnotesize", color="muted")
        c.circle((cx, cy), 0.6, color="accent", width=0.6, fill=tint("accent", 0.88))
        c.label((cx - 0.55, cy + 0.45), name, pos="center", size="footnotesize", color="accent")
    for p in list(LEFT.values()) + list(RIGHT.values()):
        c.point(p[:2], r=1.4)
    for x, y in F.items():
        p, q = LEFT[x][:2], RIGHT[y][:2]
        c.arrow((p[0] + 0.05, p[1]), (q[0] - 0.06, q[1]), width=0.4, color="ink")
    c.label((1.95, 0.55), "f", pos="center", size="footnotesize")
    # the decider for A
    c.rounded_rect(4.65, -0.75, 7.75, 0.55, 0.1, color="muted", width=0.5, dash="dashed")
    c.label((6.2, 0.55), r"\text{decider for } A", pos="above", size="scriptsize", color="muted")
    box(c, 4.85, -0.35, 5.4, 0.15, "f", size="footnotesize", math=True)
    box(c, 5.95, -0.4, 7.55, 0.2, r"\text{decider for } B", size="scriptsize", math=True)
    c.arrow((4.2, -0.1), (4.85, -0.1), width=0.5)
    c.label((4.25, -0.1), "x", pos="above right", size="footnotesize")
    c.arrow((5.4, -0.1), (5.95, -0.1), width=0.5)
    c.label((5.67, -0.1), "f(x)", pos="above", size="scriptsize")
    c.arrow((7.55, -0.1), (8.2, 0.2), width=0.5, color="accent")
    c.arrow((7.55, -0.1), (8.2, -0.4), width=0.5, color="accent")
    c.text((8.2, 0.2), "yes", pos="right", size="scriptsize")
    c.text((8.2, -0.4), "no", pos="right", size="scriptsize")
