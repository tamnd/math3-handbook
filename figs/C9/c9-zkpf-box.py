"""C9, Chapter 9, fig:zkpf-box. The two sides of a commitment, for Pedersen's commitment in a toy group.

The left panel shows the two phases: the prover sends the commitment c = g^m h^r, and later the opening (m, r), which
the verifier checks. The right panel uses the subgroup of order q = 11 of the units modulo 23, with g = 4 and
h = g^3 = 18. It marks the 11 pairs (m, r) in {0, ..., 10}^2 with g^m h^r = c for c = g^5 h^7. The program asserts that
each message m has exactly one r (so c says nothing about m), that the pairs are the solutions of m + 3r = 4 modulo 11,
and that the two marked openings (5, 7) and (6, 3) give back log_g h = 3 as (m - m')/(r' - r) modulo 11.
"""

from mhb.figlib import figure, style

P, Q, G, S = 23, 11, 4, 3
H = pow(G, S, P)
assert pow(G, Q, P) == 1 and G != 1 and H == 18


def com(m, r):
    return pow(G, m, P) * pow(H, r, P) % P


C = com(5, 7)
OPEN = [(m, r) for m in range(Q) for r in range(Q) if com(m, r) == C]
assert len(OPEN) == Q and sorted(m for m, _ in OPEN) == list(range(Q))
assert all((m + S * r) % Q == 4 for m, r in OPEN)
assert (6, 3) in OPEN and (5, 7) in OPEN
assert (5 - 6) * pow(3 - 7, -1, Q) % Q == S
assert len({com(m, r) for m in range(Q) for r in range(Q)}) == Q

ALT = ("Left: the prover sends a commitment c to the verifier, and later the opening (m, r), and the verifier checks "
       "that c equals g to the m times h to the r. Right: a grid of the 121 pairs (m, r) with m and r from 0 to 10. "
       "Eleven of them are marked, one in each column: these are the openings of one commitment. Two marked points, "
       "(5, 7) and (6, 3), are labeled.")


@figure("c9-zkpf-box", size=(5.3, 2.3), panels=2, ratios=(1.0, 0.9), share=False, aspect="auto", alt=ALT)
def box(a, b):
    a.view(-0.2, 6.2, -0.4, 4.4)
    for x, name in ((1.0, r"\mathcal{P}"), (5.0, r"\mathcal{V}")):
        a.label((x, 4.0), name, pos="center")
        a.segment((x, 3.7), (x, 0.0), color="muted", width=style.CONSTR, dash="dashed")
    a.arrow((1.1, 3.0), (4.9, 3.0), label=r"c = g^m h^r", pos="above", at=0.5)
    a.label((3.0, 2.55), r"\text{commit: } c \text{ hides } m", pos="center", size="footnotesize")
    a.arrow((1.1, 1.4), (4.9, 1.4), label=r"(m, r)", pos="above", at=0.5)
    a.label((3.0, 0.95), r"\text{open: } c \text{ binds to } m", pos="center", size="footnotesize")
    a.label((5.0, 0.35), r"c \overset{?}{=} g^m h^r", pos="right", size="footnotesize", gap=4)
    b.view(-1.6, 11.0, -1.6, 11.0)
    for m in range(Q):
        for r in range(Q):
            if (m, r) not in OPEN:
                b.point((m, r), r=0.6, color="muted")
    for p in OPEN:
        b.point(p, r=1.9, color="accent")
    b.label((5, 7), "(5, 7)", pos="above", size="footnotesize", math=True, gap=3)
    b.label((6, 3), "(6, 3)", pos="above", size="footnotesize", math=True, gap=3)
    b.segment((-0.5, -0.5), (10.5, -0.5), width=style.AXIS)
    b.segment((-0.5, -0.5), (-0.5, 10.5), width=style.AXIS)
    for t in (0, 5, 10):
        b.label((t, -0.5), str(t), pos="below", size="footnotesize", gap=2)
        b.label((-0.5, t), str(t), pos="left", size="footnotesize", gap=2)
    b.label((10.8, -0.5), "m", pos="right", size="footnotesize")
    b.label((-0.5, 10.8), "r", pos="above", size="footnotesize")
