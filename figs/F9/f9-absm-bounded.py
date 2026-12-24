"""F9, Chapter 1, fig:absm-bounded. The transitive closure of b = {{1}, 2}, which is all that a Delta_0 formula sees."""

from mhb.figlib import FULL, figure, tint

ZERO = frozenset()
ONE = frozenset([ZERO])
S1 = frozenset([ONE])
TWO = frozenset([ZERO, ONE])
B = frozenset([S1, TWO])


def closure(x):
    out = set(x)
    for y in x:
        out |= closure(y)
    return out


TC = closure(B)
assert TC == {ZERO, ONE, S1, TWO}
POS = {B: (2.2, 3.1), S1: (1.0, 2.0), TWO: (3.4, 2.0), ONE: (1.6, 1.0), ZERO: (2.8, 0.1)}
NAME = {B: "b", S1: r"\{1\}", TWO: "2", ONE: "1", ZERO: "0"}
EDGES = [(x, y) for x in POS for y in x]
assert len(EDGES) == 6 and all(POS[x][1] > POS[y][1] for x, y in EDGES)
OTHER = [((5.9, 0.6), r"\{2\}"), ((7.0, 1.4), r"\omega"), ((6.1, 2.2), r"\mathcal{P}(\omega)"), ((7.5, 2.7), r"\{b\}")]

ALT = ("The set b at the top is joined by lines to its elements {1} and 2. The set {1} is joined to 1, the set 2 to 0 "
       "and 1, and 1 to 0. A dashed frame around {1}, 2, 1 and 0 has the label TC(b). To the right, outside the frame, "
       "are four hollow points: {2}, omega, the power set of omega, and {b}.")


@figure("f9-absm-bounded", size=(FULL * 0.8, 2.2), alt=ALT)
def bounded(c):
    c.rounded_rect(0.1, -0.3, 4.4, 2.5, 0.2, color="accent", width=0.8, dash="dashed", fill=tint("accent", 0.95))
    c.label((4.4, 0.1), r"\operatorname{TC}(b)", pos="left", size="footnotesize", color="accent", gap=5)
    for x, y in EDGES:
        c.segment(POS[x], POS[y], color="muted", width=0.7)
    for x, p in POS.items():
        side = "left" if x in (S1, ONE, B) else "right"
        c.point(p, r=2.2, color="ink")
        c.label(p, NAME[x], pos=side if x != ZERO else "below left", size="footnotesize", gap=5)
    for p, name in OTHER:
        c.point(p, r=2.2, color="muted", hollow=True)
        c.label(p, name, pos="right", size="footnotesize", color="muted", gap=5)
