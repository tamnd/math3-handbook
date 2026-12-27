"""C9, Chapter 9, fig:zkpf-or. The split challenge of an OR proof, with the numbers of the vote in Section 9.6.

The vote is (C1, C2) = (g^r, g^v h^r) in the running group (P = 2039, q = 1019, g = 4) with the key h = 4^456 = 1777,
v = 1 and r = 300. Side 0 claims log_g C1 = log_h C2 and is false; side 1 claims log_g C1 = log_h (C2/g) and is true.
The proof is (A1, A2, B1, B2, E0, E1, Z0, Z1) from a run of CastVote in examples/C9/zkproofs. The program checks it
again: the hashed challenge e (first 8 bytes of SHA-256 of h, C1, C2, A1, A2, B1, B2 as big-endian 64-bit words,
modulo q) is 840 = E0 + E1, and both sides pass the check of equal logarithms. It also checks that the true side
answers Z1 = k + E1 r for the nonce k = log_g B1, and draws the split of e on a line from 0 to q.
"""

import hashlib

from mhb.figlib import figure, style, tint

P, Q, G = 2039, 1019, 4
H = pow(G, 456, P)
C1, C2, A1, A2, B1, B2, E0, E1, Z0, Z1 = 522, 701, 1913, 1054, 1225, 178, 128, 712, 344, 51
assert H == 1777 and C1 == pow(G, 300, P) and C2 == G * pow(H, 300, P) % P


def hsh(*xs):
    d = hashlib.sha256(b"".join(x.to_bytes(8, "big") for x in xs)).digest()
    return int.from_bytes(d[:8], "big") % Q


def eq_check(h, a, b, a1, a2, e, z):
    return pow(G, z, P) == a1 * pow(a, e, P) % P and pow(h, z, P) == a2 * pow(b, e, P) % P


E = hsh(H, C1, C2, A1, A2, B1, B2)
assert E == 840 and (E0 + E1) % Q == E
assert eq_check(H, C1, C2, A1, A2, E0, Z0)
assert eq_check(H, C1, C2 * pow(G, -1, P) % P, B1, B2, E1, Z1)
K = next(k for k in range(Q) if pow(G, k, P) == B1)
assert B2 == pow(H, K, P) and Z1 == (K + E1 * 300) % Q

ALT = ("A line from 0 to 1019 holds the hashed challenge e = 840, split into e0 = 128, drawn first by the prover for "
       "the false side 0, and e1 = 712, what is left, for the true side 1. Below, side 0 is simulated from e0 and its "
       "answer 344, and side 1 is a real conversation with the answer 51.")


@figure("c9-zkpf-or", size=(5.3, 2.0), aspect="auto", alt=ALT)
def orproof(c):
    c.view(-60, 1120, -2.6, 2.0)
    s = 1.0
    c.segment((0, 1.0), (Q, 1.0), width=style.AXIS)
    c.polygon([(0, 0.8), (E0, 0.8), (E0, 1.2), (0, 1.2)], fill=tint("muted", 0.5), color="muted", width=style.CTRL)
    c.polygon([(E0, 0.8), (E, 0.8), (E, 1.2), (E0, 1.2)], fill=tint("accent", 0.6), color="accent", width=style.CTRL)
    for t, txt in ((0, "0"), (Q, "q = 1019")):
        c.segment((t, 0.9), (t, 1.1), width=style.AXIS)
        c.label((t, 1.2), txt, pos="above", size="footnotesize", gap=2)
    c.label((E0 / 2, 0.8), r"e_0 = 128", pos="below", size="footnotesize", gap=3)
    c.label(((E0 + E) / 2, 0.8), r"e_1 = e - e_0 = 712", pos="below", size="footnotesize", gap=3)
    c.label((E, 1.2), r"e = 840", pos="above", size="footnotesize", gap=2)
    c.rounded_rect(-40, -2.4, 500, -0.6, 25 * s, color="muted", width=style.CTRL)
    c.rounded_rect(560, -2.4, 1100, -0.6, 25 * s, color="accent", width=style.CTRL)
    c.label((230, -1.05), r"\text{side 0, false: simulated}", pos="center", size="footnotesize")
    c.label((230, -1.65), r"\text{choose } e_0, \; z_0 = 344 \text{, then compute } a_0", pos="center", size="footnotesize")
    c.label((230, -2.15), r"a_0 = (1913, 1054)", pos="center", size="footnotesize")
    c.label((830, -1.05), r"\text{side 1, true: real}", pos="center", size="footnotesize")
    c.label((830, -1.65), r"a_1 = (g^k, h^k) \text{ first, then get } e_1", pos="center", size="footnotesize")
    c.label((830, -2.15), r"z_1 = k + e_1 r = 51", pos="center", size="footnotesize")
