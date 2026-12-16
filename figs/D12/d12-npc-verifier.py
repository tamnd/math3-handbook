"""D12, Chapter 11, fig:npc-verifier. An instance and a certificate fed to a verifier with a polynomial clock.

The instance is a graph on 6 vertices with k = 4, and the certificate is the list of the vertices 1, 2, 4, 5. The
program checks, as alg:npc-verify-clique does, that the certificate has k distinct vertices, pairwise adjacent, so the
verifier says yes; it counts the k(k-1)/2 = 6 pairs it tests.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

N, K = 6, 4
EDGES = [(0, 1), (1, 2), (1, 4), (1, 5), (2, 4), (2, 5), (4, 5), (2, 3), (3, 4), (0, 5)]
CERT = [1, 2, 4, 5]
ADJ = {frozenset(e) for e in EDGES}
PAIRS = list(combinations(CERT, 2))
assert len(set(CERT)) == K and all(frozenset(p) in ADJ for p in PAIRS) and len(PAIRS) == 6
POS = {v: (0.55 * math.cos(math.pi / 2 + 2 * math.pi * v / N), 0.55 * math.sin(math.pi / 2 + 2 * math.pi * v / N))
       for v in range(N)}

ALT = ("Left: an instance, a graph on the vertices 0 to 5 with the edges "
       + ", ".join(f"{u}{v}" for u, v in EDGES) + ", and the number k = 4. Below it, a certificate, the list 1, 2, 4, "
       "5. Arrows lead from both into a box marked verifier, with a clock that allows at most p(n) steps. An arrow "
       "leads out to the answer yes, since the four vertices are pairwise adjacent.")


@figure("d12-npc-verifier", size=(FULL, 1.9), alt=ALT)
def verifier(c):
    for u, v in EDGES:
        hot = u in CERT and v in CERT
        c.segment(POS[u], POS[v], color="accent" if hot else "muted", width=style.CURVE if hot else style.CTRL)
    for v in range(N):
        hot = v in CERT
        c.circle(POS[v], 0.11, color="accent" if hot else "ink", width=style.CTRL,
                 fill=tint("accent", 0.75) if hot else "white")
        c.label(POS[v], str(v), pos="center", size="scriptsize")
    c.text((0, 0.75), "instance: G and k = 4", pos="above", size="footnotesize")
    c.text((0, -0.85), "certificate: 1, 2, 4, 5", pos="below", size="footnotesize", color="accent")
    c.rounded_rect(1.7, -0.45, 3.3, 0.45, 0.1, color="ink", width=style.CTRL)
    c.text((2.5, 0.12), "verifier V", pos="center", size="footnotesize")
    c.text((2.5, -0.2), "at most p(n) steps", pos="center", size="scriptsize", color="muted")
    c.arrow((0.75, 0.2), (1.65, 0.15), color="ink", width=style.CTRL)
    c.arrow((0.9, -0.95), (1.65, -0.2), color="accent", width=style.CTRL)
    c.arrow((3.35, 0), (4.1, 0), color="ink", width=style.CTRL)
    c.text((4.15, 0), "yes", pos="right", size="footnotesize")
