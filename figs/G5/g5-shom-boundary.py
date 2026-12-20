"""G5, Chapter 6, fig:shom-boundary. The boundary of the 2-simplex [v_0, v_1, v_2].

Left: the triangle with the arrows v_0 -> v_1, v_0 -> v_2 and v_1 -> v_2 of its order. Right: the 1-chain
[v_1, v_2] - [v_0, v_2] + [v_0, v_1], with the edge [v_0, v_2] drawn against its order because of its sign, so that the
three arrows go once round. The program computes the boundary from the formula sum (-1)^i d_i, checks that with the
signs the arrows form a cycle, and checks that the boundary of the boundary is 0.
"""

from collections import Counter

import numpy as np

from mhb.figlib import FULL, figure

V = [np.array(p, float) for p in ((0, 0), (1.2, 0), (0.55, 0.95))]


def bd(s):
    """The boundary of an ordered simplex, as a Counter of faces."""
    out = Counter()
    for i in range(len(s)):
        out[s[:i] + s[i + 1:]] += (-1) ** i
    return out


B = bd((0, 1, 2))
assert B == Counter({(1, 2): 1, (0, 2): -1, (0, 1): 1})
BB = Counter()
for f, m in B.items():
    for g, k in bd(f).items():
        BB[g] += m * k
assert all(v == 0 for v in BB.values())
# with the signs, each edge runs from tail to head, and the heads are the tails in turn: a cycle
signed = [(f if m > 0 else f[::-1]) for f, m in B.items()]
assert sorted(t for t, h in signed) == sorted(h for t, h in signed) == [0, 1, 2]

ALT = ("Two triangles with vertices v zero, v one, v two. On the left the arrows go from v zero to v one, from v zero "
       "to v two and from v one to v two. On the right the arrows go round the triangle, from v zero to v one to v "
       "two and back to v zero, labelled plus v one v two, minus v zero v two and plus v zero v one.")

POS = {0: "below left", 1: "below right", 2: "above"}


def tri(c, arrows, labels=None):
    c.region(V, color="accent", k=0.8)
    for t, h in arrows:
        c.segment(V[t], V[h], width=0.8)
        c.arrow(V[t] + 0.44 * (V[h] - V[t]), V[t] + 0.58 * (V[h] - V[t]), width=0.9)
    for i in range(3):
        c.point(V[i], f"v_{i}", pos=POS[i], r=1.8, size="footnotesize")
    if labels:
        ctr = sum(V) / 3
        for (t, h), s in zip(arrows, labels):
            m = (V[t] + V[h]) / 2
            d = m - ctr
            ang = float(np.degrees(np.arctan2(d[1], d[0])))
            c.label(m, s, pos=ang, size="scriptsize")


@figure("g5-shom-boundary", size=(FULL * 0.75, 1.5), panels=2, alt=ALT)
def plot(a, b):
    tri(a, [(0, 1), (0, 2), (1, 2)])
    tri(b, [(0, 1), (1, 2), (2, 0)], ["+[v_0, v_1]", "+[v_1, v_2]", "-[v_0, v_2]"])
    for c in (a, b):
        c.view(-0.45, 1.65, -0.3, 1.2)
