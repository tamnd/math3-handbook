"""G1, Chapter 5, fig:tcpt-variants. The four forms of compactness and the implications between them.

Boxes for compact, sequentially compact, countably compact and limit point compact. Solid arrows are parts 1 and 2 of
thm:tcpt-variants. Dashed arrows, each with a cross, fail; the label names the counterexample: the product
{0,1}^{P(N)} (compact, not sequentially compact), the ordinals [0, omega_1) (sequentially compact, not compact) and
N x {a, b} with {a, b} indiscrete (limit point compact, not countably compact). The program checks the last example
on an initial part of N: each nonempty set has a limit point, and the open cover by the sets {n} x {a, b} has no
proper subcover.
"""

import itertools

from mhb.figlib import FULL, figure

PTS = [(n, s) for n in range(4) for s in "ab"]
OPEN = lambda p: {(p[0], "a"), (p[0], "b")}                              # the least open set about p
for k in range(1, 4):
    for A in itertools.combinations(PTS, k):
        assert any(OPEN(p) - {p} & set(A) for p in PTS)               # some point is a limit point of A
for n in range(4):
    assert all(OPEN((n, "a")) - OPEN((m, "a")) for m in range(4) if m != n)
ALT = ("Four boxes. At the top left, compact; at the top right, sequentially compact; in the middle, countably "
       "compact; at the bottom, limit point compact. Solid arrows go from compact and from sequentially compact down "
       "to countably compact, and from countably compact down to limit point compact. Dashed arrows with a cross go "
       "between compact and sequentially compact in both directions, labelled with the product of copies of {0, 1} "
       "and with the ordinals below omega one, and from limit point compact back to countably compact, labelled "
       "N times {a, b}.")

BOX = {"cpt": (-2.2, 2.0), "seq": (2.2, 2.0), "cnt": (0.0, 0.3), "lpc": (0.0, -1.4)}
TXT = {"cpt": "compact", "seq": "sequentially compact", "cnt": "countably compact", "lpc": "limit point compact"}
HW, HH = 1.35, 0.3


def cross(c, p, q):
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    d = 0.12
    c.segment((m[0] - d, m[1] - d), (m[0] + d, m[1] + d), color="accent", width=1.0)
    c.segment((m[0] - d, m[1] + d), (m[0] + d, m[1] - d), color="accent", width=1.0)


@figure("g1-tcpt-variants", size=(FULL * 0.9, 2.6), alt=ALT)
def variants(c):
    c.view(-3.9, 3.9, -1.9, 2.55)
    for k, (x, y) in BOX.items():
        c.rounded_rect(x - HW, y - HH, x + HW, y + HH, 0.12, color="ink", width=0.6)
        c.text((x, y), TXT[k], size="footnotesize")
    c.arrow((-1.6, 2.0 - HH), (-0.5, 0.3 + HH))
    c.arrow((1.6, 2.0 - HH), (0.5, 0.3 + HH))
    c.arrow((-0.25, 0.3 - HH), (-0.25, -1.4 + HH))
    p, q = (-2.2 + HW, 2.12), (2.2 - HW, 2.12)
    c.arrow(p, q, color="accent", dash="dashed")
    cross(c, p, q)
    c.label(((p[0] + q[0]) / 2, 2.12), r"\{0,1\}^{\mathcal{P}(\mathbb{N})}", pos="above", size="scriptsize",
            color="accent", gap=8)
    p, q = (2.2 - HW, 1.88), (-2.2 + HW, 1.88)
    c.arrow(p, q, color="accent", dash="dashed")
    cross(c, p, q)
    c.label(((p[0] + q[0]) / 2, 1.88), r"[0, \omega_1)", pos="below", size="scriptsize", color="accent", gap=8)
    p, q = (0.25, -1.4 + HH), (0.25, 0.3 - HH)
    c.arrow(p, q, color="accent", dash="dashed")
    cross(c, p, q)
    c.label((0.4, -0.55), r"\mathbb{N} \times \{a, b\}", pos="right", size="scriptsize", color="accent", gap=4)
