"""D13, Chapter 10, fig:mdm-map. Classes of matroids as nested regions, with one example in each part: V_8 is
representable over no field (thm:mdm-vamos); U_{2,5} is representable over F_4 (prop:mdm-line) but not over F_2 or
F_3; F_7 is binary and not ternary, and U_{2,4} is ternary and not binary (prop:mdm-fano, prop:mdm-line); M(K_4) is
regular. The overlap of binary and ternary is tinted: it is the class of regular matroids (sec:mdm-frontier).
Checked: each example dot and each name lies in exactly the regions that it should, and the tinted lens is the
overlap of the two ovals."""

import math

from mhb.figlib import figure

ALL = (0.0, 0.0, 5.2, 3.0)
REP = (0.15, 0.15, 4.45, 2.6)
BIN = ((1.75, 1.2), 1.4, 0.9)
TER = ((2.85, 1.2), 1.4, 0.9)


def in_rect(p, r):
    return r[0] < p[0] < r[2] and r[1] < p[1] < r[3]


def in_ell(p, e, slack=1.0):
    (cx, cy), a, b = e
    return ((p[0] - cx) / a) ** 2 + ((p[1] - cy) / b) ** 2 < slack


def ell_pt(e, t):
    (cx, cy), a, b = e
    return (cx + a * math.cos(t), cy + b * math.sin(t))


def ell_pts(e, n=96):
    return [ell_pt(e, 2 * math.pi * k / n) for k in range(n)]


def lens(n=400):
    """The overlap of BIN and TER: the right arc of BIN from bottom to top, then the left arc of TER from top to
    bottom."""
    ts = [-math.pi + 2 * math.pi * k / n for k in range(n + 1)]
    right = [ell_pt(BIN, t) for t in ts if in_ell(ell_pt(BIN, t), TER, 1.0 + 1e-9)]
    left = [ell_pt(TER, t + math.pi) for t in ts if in_ell(ell_pt(TER, t + math.pi), BIN, 1.0 + 1e-9)]
    return right + left


LENS = lens()
for p in LENS:
    assert in_ell(p, BIN, 1.0 + 1e-6) and in_ell(p, TER, 1.0 + 1e-6)
for e in (BIN, TER):
    for p in ell_pts(e):
        assert in_rect(p, REP)

# (place, label, inside rep, binary, ternary)
DOTS = [((4.75, 0.5), "V_8", False, False, False),
        ((4.05, 2.3), "U_{2,5}", True, False, False),
        ((0.85, 1.05), "F_7", True, True, False),
        ((3.75, 1.05), "U_{2,4}", True, False, True),
        ((2.3, 1.0), "M(K_4)", True, True, True)]
for p, _, r, b, t in DOTS:
    assert (in_rect(p, REP), in_ell(p, BIN), in_ell(p, TER)) == (r, b, t)

NAMES = [((0.12, 2.78), "all matroids", False, False, False),
         ((0.3, 2.42), "representable over some field", True, False, False),
         ((0.75, 1.55), "binary", True, True, False),
         ((3.3, 1.55), "ternary", True, False, True),
         ((2.3, 1.48), "regular", True, True, True)]
for p, _, r, b, t in NAMES:
    assert (in_rect(p, REP), in_ell(p, BIN), in_ell(p, TER)) == (r, b, t)

ALT = ("A large box marked all matroids holds a smaller box marked representable over some field, with the dot "
       "V_8 outside the smaller box. Inside the smaller box are two overlapping ovals, binary on the left and "
       "ternary on the right, and the dot U_{2,5} outside both. The dot F_7 is only in binary, the dot U_{2,4} is "
       "only in ternary. The overlap of the two ovals is tinted, marked regular, and holds the dot M(K_4).")


@figure("d13-mdm-map", size=(4.9, 2.85), aspect="equal", alt=ALT)
def classes(c):
    c.region(LENS, color="accent")
    c.rounded_rect(*ALL, 0.15, color="ink", width=0.8)
    c.rounded_rect(*REP, 0.15, color="ink", width=0.8)
    c.path(ell_pts(BIN), closed=True, color="accent", width=1.0)
    c.path(ell_pts(TER), closed=True, color="accent", width=1.0, dash="dashed")
    for p, text, *_ in NAMES:
        c.text(p, text, pos="right" if text not in ("regular",) else "center", size="small")
    for p, text, *_ in DOTS:
        c.point(p, label=text, pos="right" if text not in ("M(K_4)",) else "below", r=1.8)
