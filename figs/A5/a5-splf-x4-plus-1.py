"""A5, Chapter 2, fig:splf-x4-plus-1. The roots of x^4 + 1 and the subfields of Q(zeta_8).

Left: the eighth roots of unity on the unit circle; the odd powers of zeta = e^(2 pi i/8) are the roots of x^4 + 1
(filled), the even powers are +-1, +-i (open). Right: Q(zeta) = Q(i, sqrt 2) over its three quadratic subfields
Q(i), Q(sqrt 2), Q(i sqrt 2) over Q, with the element of each made from zeta. The program checks the identities
zeta^2 = i, zeta + zeta^7 = sqrt 2 and zeta + zeta^3 = i sqrt 2.
"""

import cmath
import math

from mhb.figlib import figure

Z = cmath.exp(2j * math.pi / 8)
assert all(abs((Z ** k) ** 4 + 1) < 1e-12 for k in (1, 3, 5, 7))
assert abs(Z ** 2 - 1j) < 1e-12
assert abs(Z + Z ** 7 - math.sqrt(2)) < 1e-12
assert abs(Z + Z ** 3 - 1j * math.sqrt(2)) < 1e-12

ALT = ("Two panels. Left: the unit circle with eight dots at the eighth roots of unity. The four at odd powers of "
       "zeta, on the diagonals, are filled: the roots of x to the 4 plus 1. The four on the axes, plus or minus 1 and "
       "plus or minus i, are open. Right: a diamond of fields. Bottom Q, middle Q of i with i equal to zeta squared, "
       "Q of root 2 with root 2 equal to zeta plus zeta to the 7, Q of i root 2 with i root 2 equal to zeta plus zeta "
       "cubed, and top Q of zeta. Every edge is marked 2.")

NODES = {"Q": (0, 0), "i": (-2.0, 1.6), "2": (0, 1.6), "m": (2.0, 1.6), "T": (0, 3.2)}
TOP = {"Q": r"\mathbb{Q}", "i": r"\mathbb{Q}(i)", "2": r"\mathbb{Q}(\sqrt 2)", "m": r"\mathbb{Q}(i\sqrt 2)",
       "T": r"\mathbb{Q}(\zeta)"}
SUB = {"i": r"i = \zeta^2", "2": r"\sqrt 2 = \zeta + \zeta^7", "m": r"i\sqrt 2 = \zeta + \zeta^3"}
HALF = {"Q": 0.32, "i": 0.62, "2": 0.78, "m": 0.78, "T": 0.5}
HH = {"Q": 0.27, "i": 0.42, "2": 0.42, "m": 0.42, "T": 0.27}


@figure("a5-splf-x4-plus-1", size=(5.3, 2.6), panels=2, ratios=(1.0, 1.6), share=False, alt=ALT)
def fig(left, right):
    left.axes(-1.45, 1.45, -1.4, 1.4, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(),
              yticks=(), zero="")
    left.circle((0, 0), 1.0, color="muted", width=0.5, dash="dashed")
    pos = {1: "above right", 3: "above left", 5: "below left", 7: "below right"}
    for k in range(8):
        z = Z ** k
        p = (z.real, z.imag)
        if k % 2:
            left.point(p, rf"\zeta^{k}" if k > 1 else r"\zeta", pos=pos[k], color="accent", r=2.4, lcolor="ink")
        else:
            left.point(p, None, color="ink", hollow=True, r=2.0)

    for m in ("i", "2", "m"):
        for lo, hi in (("Q", m), (m, "T")):
            (x0, y0), (x1, y1) = NODES[lo], NODES[hi]
            right.segment((x0, y0 + HH[lo]), (x1, y1 - HH[hi]), color="ink", width=0.6)
            side = "right" if x0 + x1 > 0 or (x0 == x1 == 0) else "left"
            right.label(((x0 + x1) / 2, (y0 + y1) / 2), "2", pos=(side if x0 == x1 else ("above " if (side == "left") == ((y1 - y0) * (x1 - x0) > 0) else "below ") + side), size="footnotesize", color="accent")
    for k, (x, y) in NODES.items():
        w, hh = HALF[k], HH[k]
        right.rounded_rect(x - w, y - hh, x + w, y + hh, 0.1, color="ink", width=0.6, fill="white")
        if k in SUB:
            right.label((x, y + 0.14), TOP[k], pos="center")
            right.label((x, y - 0.2), SUB[k], pos="center", size="scriptsize", color="muted")
        else:
            right.label((x, y), TOP[k], pos="center")
