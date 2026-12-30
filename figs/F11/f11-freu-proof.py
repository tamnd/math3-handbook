"""F11, Chapter 10, fig:freu-proof. The results that feed the proof of the Freudenthal suspension theorem.

Three boxes at the top for the chapters that the proof draws on: Chapter 7 (truncations, connected maps), Chapter 6
(suspension, paths over in a family of functions) and Chapter 4 (univalence). Two boxes in the middle: the wedge
connectivity lemma, which uses Chapter 7, and the codes, which use Chapters 6 and 4 and the lemma. One box at the
bottom: the theorem, which uses the codes and the lemma.

The program checks that no arrow crosses another arrow, and that each arrow starts and ends on the edge of a box.
"""

import itertools

import numpy as np

from mhb.figlib import figure

W, H = 5.3, 2.7
BH = 0.5                    # the height of a box
BOX = {                     # the center, the width and the two lines of each box
    "c7": (0.85, 2.3, 1.6, ["Chapter 7", "connectivity"]),
    "c6": (2.65, 2.3, 1.6, ["Chapter 6", "suspension"]),
    "c4": (4.45, 2.3, 1.6, ["Chapter 4", "univalence"]),
    "wedge": (1.15, 1.35, 2.1, ["wedge connectivity", "a map on two axes"]),
    "codes": (4.05, 1.35, 2.0, ["the codes", "a family over the poles"]),
    "thm": (2.65, 0.45, 2.3, ["Freudenthal", "suspension theorem"]),
}
EDGES = [("c7", "wedge"), ("c6", "codes"), ("c4", "codes"), ("wedge", "codes"), ("codes", "thm"), ("wedge", "thm")]


def exit_point(a, b):
    """The point where the segment from the center of box a to the center of box b leaves box a."""
    (xa, ya, bw, _), (xb, yb, _, _) = BOX[a], BOX[b]
    d = np.array([xb - xa, yb - ya])
    s = min(bw / 2 / abs(d[0]) if d[0] else np.inf, BH / 2 / abs(d[1]) if d[1] else np.inf)
    return np.array([xa, ya]) + s * d


SEGS = {(a, b): (exit_point(a, b), exit_point(b, a)) for a, b in EDGES}


def crosses(p, q, r, s):
    def o(a, b, c):
        return np.sign((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
    return o(p, q, r) * o(p, q, s) < 0 and o(r, s, p) * o(r, s, q) < 0


for e, f in itertools.combinations(EDGES, 2):
    assert not crosses(*SEGS[e], *SEGS[f]), (e, f)

ALT = ("Six boxes joined by arrows. Top row: Chapter 7 (connectivity), Chapter 6 (suspension), Chapter 4 (univalence). "
       "Middle row: wedge connectivity (a map on two axes), with an arrow from Chapter 7; the codes (a family over "
       "the poles), with arrows from Chapter 6, Chapter 4 and wedge connectivity. Bottom: the Freudenthal suspension theorem, with "
       "arrows from the codes and from wedge connectivity.")


@figure("f11-freu-proof", size=(W, H), alt=ALT)
def proof(c):
    c.view(0, W, 0.1, H)
    for key, (x, y, bw, lines) in BOX.items():
        c.rounded_rect(x - bw / 2, y - BH / 2, x + bw / 2, y + BH / 2, 0.08,
                       color="accent" if key == "thm" else "muted", width=0.6)
        c.text((x, y + 0.1), lines[0], size="footnotesize")
        c.text((x, y - 0.12), lines[1], size="scriptsize", color="muted")
    for e in EDGES:
        p, q = SEGS[e]
        c.arrow(p, q, width=0.6)
