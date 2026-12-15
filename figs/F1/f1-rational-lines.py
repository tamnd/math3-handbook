"""F1, Chapter 11, fig:rational-lines. The pairs (a, b) with b different from 0, drawn as lattice points (b, a).

Two pairs are equivalent when ad = bc, and then the points lie on one line through the origin, with slope a/b. The
class of (1, 2), the rational number 1/2, is in the accent; the classes of 1 and of -2/3 are drawn in grey. The
method: the program groups the points by the relation itself and checks that each group lies on one line through
the origin, and that the accent class is the set of points with 2a = b.
"""

from fractions import Fraction as Fr

from mhb.figlib import figure, style

B, A = 4, 3
PTS = [(b, a) for b in range(-B, B + 1) for a in range(-A, A + 1) if b != 0]


def rel(p, q):
    (b, a), (d, c) = p, q
    return a * d == b * c


GROUPS = {}
for p in PTS:
    GROUPS.setdefault(next(q for q in PTS if rel(p, q)), []).append(p)
for g in GROUPS.values():
    assert len({Fr(a, b) for b, a in g}) == 1
HALF = [p for p in PTS if rel(p, (2, 1))]
assert sorted(HALF) == [(-4, -2), (-2, -1), (2, 1), (4, 2)]
LINES = [(Fr(1, 2), "accent", r"\tfrac12"), (Fr(1), "muted", "1"), (Fr(-2, 3), "muted", r"-\tfrac23")]

S = 0.38
ALT = ("Lattice points (b, a) for b from -4 to 4 without 0, and a from -3 to 3, with b to the right and a upwards. "
       "The column b = 0 is empty and the origin is a hollow circle. A coloured line through the origin passes "
       "through (2, 1), (4, 2), (-2, -1) and (-4, -2) and is marked 1/2. Grey lines through the origin are marked "
       "1 and -2/3.")


@figure("f1-rational-lines", size=(3.3, 2.6), alt=ALT)
def lines(c):
    c.axes(-B * S - 0.2, B * S + 0.2, -A * S - 0.2, A * S + 0.2, xlabel="b", ylabel="a", xticks=[], yticks=[],
           zero="")
    for r, col, lab in LINES:
        x = min(B, A / abs(r)) * S + 0.1
        y = float(r) * x
        c.segment((-x, -y), (x, y), color=col, width=style.CURVE if col == "accent" else style.CTRL,
                  dash="solid" if col == "accent" else "dashed")
        c.label((x, y), lab, pos="right" if abs(y) < A * S else ("above" if y > 0 else "below"), color=col,
                size="footnotesize")
    for b, a in PTS:
        hot = (b, a) in HALF
        c.point((b * S, a * S), color="accent" if hot else "ink", r=1.8 if hot else 1.1)
    c.point((0, 0), hollow=True, r=1.8)
    for t in (2, 4):
        c.label((t * S, 0), str(t), pos="below", size="scriptsize", color="muted")
