"""A14, Chapter 6, fig:alc-malcev-chain. Left: a Mal'cev chain c = z0, z1, z2, z3 = d, whose steps are images of the
pair {a, b} under unary polynomials p1, p2, p3. Right: in the chain 5 = {0 < 1 < 2 < 3 < 4}, the polynomial
(x v 1) ^ 3 sends 0 to 1 and 4 to 3. Checked: the values of the polynomial on the chain, and that it keeps the order."""

from mhb.figlib import figure


def p(x):
    return min(max(x, 1), 3)


assert p(0) == 1 and p(4) == 3
assert all(p(x) <= p(y) for x in range(5) for y in range(x, 5))

Z = [(0.0, 0.0), (1.0, 0.7), (2.0, 0.1), (3.0, 0.8)]
NAMES = ["c = z_0", "z_1", "z_2", "z_3 = d"]

ALT = ("Left: the pair a, b drawn as a short colored segment on the far left, and a zigzag of four points to its "
       "right, c = z0, z1, z2 and z3 = d. The three steps of the zigzag are marked p1, p2 and p3. Right: the chain "
       "0, 1, 2, 3, 4 drawn upward; colored arrows go from 0 to 1 and from 4 to 3.")


@figure("a14-alc-malcev-chain", size=(4.4, 1.6), panels=2, cols=2, ratios=(2.2, 1.0), alt=ALT)
def malcev(c1, c2):
    c1.segment((-1.4, 0.0), (-1.4, 0.8), color="accent", width=1.2)
    c1.point((-1.4, 0.0), label="a", pos="left", r=1.8, color="accent")
    c1.point((-1.4, 0.8), label="b", pos="left", r=1.8, color="accent")
    for k in range(3):
        c1.segment(Z[k], Z[k + 1], color="accent", width=1.0)
        mid = ((Z[k][0] + Z[k + 1][0]) / 2, (Z[k][1] + Z[k + 1][1]) / 2)
        c1.label(mid, f"p_{k + 1}", pos="above left" if k % 2 == 0 else "above right", size="scriptsize")
    for k, (q, s) in enumerate(zip(Z, NAMES)):
        c1.point(q, label=s, pos="below" if q[1] < 0.5 else "above", r=1.8)
    for y in range(4):
        c2.segment((0, 0.45 * y), (0, 0.45 * (y + 1)), color="ink", width=0.6)
    for y in range(5):
        c2.point((0, 0.45 * y), label=str(y), pos="left", r=1.8)
    c2.arrow((0.12, 0.0), (0.12, 0.45), color="accent", width=0.8)
    c2.arrow((0.12, 1.8), (0.12, 1.35), color="accent", width=0.8)
    c2.label((0.25, 0.9), r"(x \vee 1) \wedge 3", pos="right", size="scriptsize")
