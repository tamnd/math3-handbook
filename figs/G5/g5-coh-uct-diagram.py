"""G5, Chapter 9, fig:coh-uct-diagram. The universal coefficient theorem as a split short exact sequence.

Five nodes on a line: 0, Ext(H_{n-1}(C), G), H^n(C; G), Hom(H_n(C), G) and 0, joined by arrows, with the map h
from the middle group to the Hom group. A dashed arc below goes back from the Hom group to the middle group: a
splitting s with h s = 1. Notes in grey under the outer groups say where they come from. The program checks on the
example of RP^2 with G = Z (H_0 = Z, H_1 = Z/2, H_2 = 0) that the orders in each degree multiply as a short exact
sequence asks: |Ext(H_{n-1}, Z)| |Hom(H_n, Z)| matches H^n = Z, 0, Z/2 in the free rank and the torsion.
"""

import numpy as np

from mhb.figlib import FULL, figure

# RP^2: homology (rank, torsion orders) and the cohomology the text computes
H = {0: (1, []), 1: (0, [2]), 2: (0, [])}
COH = {0: (1, []), 1: (0, []), 2: (0, [2])}
for n in range(3):
    hom = H[n][0]                                  # Hom(H_n, Z) is free of the rank of H_n
    ext = H[n - 1][1] if n >= 1 else []            # Ext(H_{n-1}, Z) is the torsion of H_{n-1}
    assert COH[n] == (hom, ext), n

X = {"0a": 0.0, "ext": 2.1, "mid": 4.75, "hom": 7.4, "0b": 9.6}
TEXT = {"0a": "0", "ext": "\\operatorname{Ext}(H_{n-1}(C), G)", "mid": "H^n(C; G)",
        "hom": "\\operatorname{Hom}(H_n(C), G)", "0b": "0"}
HALFW = {"0a": 0.2, "ext": 1.05, "mid": 0.6, "hom": 0.9, "0b": 0.2}
ORDER = ["0a", "ext", "mid", "hom", "0b"]
assert all(X[ORDER[i]] + HALFW[ORDER[i]] < X[ORDER[i + 1]] - HALFW[ORDER[i + 1]] for i in range(4))

ALT = ("A row of five entries joined by arrows: 0, then Ext of H sub n minus 1 of C and G, then H superscript n of "
       "C with coefficients in G, then Hom of H sub n of C and G, then 0. The arrow into Hom is labelled h. A "
       "dashed curved arrow goes back below the row from Hom to the middle group. Grey notes under the outer "
       "groups read: from the torsion of H sub n minus 1, and from H sub n.")


@figure("g5-coh-uct-diagram", size=(FULL, 1.15), alt=ALT)
def plot(c):
    for k in ORDER:
        c.label((X[k], 0), TEXT[k], pos="center", size="small")
    for i in range(4):
        a, b = ORDER[i], ORDER[i + 1]
        c.arrow((X[a] + HALFW[a] + 0.08, 0), (X[b] - HALFW[b] - 0.08, 0), width=0.7,
                label="h" if a == "mid" else None, pos="above", at=0.5)
    x0, x1 = X["hom"] - 0.35, X["mid"] + 0.15
    t = np.linspace(0.0, np.pi, 40)
    pts = [((x0 + x1) / 2 + (x0 - x1) / 2 * np.cos(s), -0.24 - 0.5 * np.sin(s)) for s in t]
    c.path(pts, color="accent", width=0.8, dash="dashed", arrow="->")
    c.label(((x0 + x1) / 2, -0.74), "s", pos="below", size="footnotesize", color="accent")
    c.text((X["ext"], -0.5), "from the torsion of $H_{n-1}$", size="footnotesize", color="muted")
    c.text((X["hom"] + 0.55, -0.5), "from $H_n$", size="footnotesize", color="muted")
    c.view(-0.4, 10.0, -1.1, 0.45)
