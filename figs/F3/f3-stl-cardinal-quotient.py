"""F3, Chapter 11, fig:stl-cardinal-quotient. Types grouped into classes by equivalences.

Each oval is one class of types under the relation "there is an equivalence"; the cardinal of each type is the
name of its class. The classes 2, aleph_0 and 2^aleph_0 are drawn with three or four types each.
"""

import math

from mhb.figlib import FULL, figure, tint

CLASSES = [
    (r"2", [r"\mathtt{Bool}", r"\mathtt{Fin}\ 2", r"\mathtt{Prop}"]),
    (r"\aleph_0", [r"\mathbb{N}", r"\mathbb{Z}", r"\mathbb{Q}", r"\mathtt{List}\ \mathbb{N}"]),
    (r"2^{\aleph_0}", [r"\mathbb{R}", r"\mathtt{Set}\ \mathbb{N}", r"\mathbb{N} \to \mathtt{Bool}"]),
]
assert all(len(ts) >= 3 for _, ts in CLASSES)

ALT = ("Three ovals side by side. The first holds the types Bool, Fin 2 and Prop and is labelled 2. The second holds "
       "N, Z, Q and List N and is labelled aleph 0. The third holds R, Set N and N to Bool and is labelled 2 to the "
       "aleph 0. Dashed lines inside each oval join its types, for the equivalences between them.")


def oval(cx, cy, a, b, k=48):
    return [(cx + a * math.cos(2 * math.pi * i / k), cy + b * math.sin(2 * math.pi * i / k)) for i in range(k)]


@figure("f3-stl-cardinal-quotient", size=(FULL * 0.9, 1.7), alt=ALT)
def cardinal_quotient(c):
    for i, (card, types) in enumerate(CLASSES):
        cx = i * 3.3
        c.polygon(oval(cx, 0, 1.45, 0.95), color="accent", fill=tint("accent", 0.92), width=0.6)
        c.label((cx, -0.95), rf"\#\alpha = {card}", pos="below", size="footnotesize", color="accent")
        pts = [(cx - 0.75 + 1.5 * (j % 2), 0.35 - 0.65 * (j // 2)) if len(types) == 4
               else [(cx - 0.75, 0.35), (cx + 0.75, 0.35), (cx, -0.3)][j] for j in range(len(types))]
        for j in range(len(pts) - 1):
            c.segment(pts[j], pts[j + 1], color="muted", width=0.4, dash="dashed")
        for p, t in zip(pts, types):
            c.point(p, r=1.5, color="ink")
            c.label(p, t, pos="above" if p[1] > 0 else "below", size="scriptsize")
