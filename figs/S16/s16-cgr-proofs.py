"""S16, Chapter 2, fig:cgr-base-angles, fig:cgr-asa and fig:cgr-sss.

fig:cgr-base-angles: (a) a triangle ABC with AB = AC; (b) the same triangle turned over and read as ACB, so that the
matching A to A, B to C, C to B is a congruence (the proof of Pappus).
fig:cgr-asa: (a) the triangle ABC with the side AB and the angles at A and B marked; (b) the triangle DEF with the
same marks, and a point C' on the ray DF with DC' = AC, drawn away from F to show what the proof rules out.
fig:cgr-sss: the proof of SSS. The triangle ABG is the copy of DEF on the other side of AB, so G is the mirror image
of C in the line AB, and CG meets the line AB at H: (a) H between A and B; (b) H = A; (c) H beyond A.

Method: G is the reflection of C in the x-axis, which is the line AB; check() tests AG = AC and BG = BC.
"""
import math

import numpy as np

from mhb.figlib import FULL, figure

from s16kit_cgr import FILL, FILL2, ang, check, dist, names, tri


ALT_CGR_BASE_ANGLES = ("The same triangle twice, A at the top, one tick on each slanted side and one arc at each "
                       "base angle. (a) B at the bottom left, C at the bottom right. (b) C at the left, B at the "
                       "right.")


@figure("s16-cgr-base-angles", size=(3.6, 1.6), panels=2, alt=ALT_CGR_BASE_ANGLES)
def base_angles(a, b):
    A, B, C = (0.8, 1.5), (0.0, 0.0), (1.6, 0.0)
    for c, nm, fill in ((a, ("A", "B", "C"), FILL), (b, ("A", "C", "B"), FILL2)):
        tri(c, A, B, C, fill=fill)
        c.equal_marks(A, B, 1)
        c.equal_marks(A, C, 1)
        ang(c, B, C, A, 1, color="series3")
        ang(c, C, A, B, 1, color="series3")
        names(c, dict(zip(nm, (A, B, C))))
    a.caption = "the triangle $ABC$"
    b.caption = "the same triangle as $ACB$"
    check("AB = AC", dist(A, B), dist(A, C))


ALT_CGR_ASA = ("(a) The shaded triangle ABC; AB has one tick, the angle at A one arc, the angle at B two. (b) The "
               "shaded triangle DEF, DE with one tick; DF runs on, dashed, past F to C', and a dashed segment joins "
               "C' to E.")


@figure("s16-cgr-asa", size=(4.6, 1.6), panels=2, alt=ALT_CGR_ASA)
def asa(a, b):
    A, B, C = np.array((0.0, 0.0)), np.array((2.0, 0.0)), np.array((0.7, 1.2))
    tri(a, A, B, C, fill=FILL)
    tri(b, A, B, C, fill=FILL2)
    for c, X, Y, Z in ((a, A, B, C), (b, A, B, C)):
        c.equal_marks(X, Y, 1)
        ang(c, X, Y, Z, 1, color="series3")
        ang(c, Y, X, Z, 2, color="series3")
    names(a, {"A": A, "B": B, "C": C})
    names(b, {"D": A, "E": B, "F": C})
    Cp = A + 1.35 * (C - A)
    b.segment(C, Cp, color="muted", dash="dashed")
    b.segment(B, Cp, color="muted", dash="dashed")
    b.point(Cp, r=1.4)
    b.label(Cp, "C'", pos="above", gap=3)
    a.caption = "the triangle $ABC$"
    b.caption = "if $C'$ were not $F$"


def sss_case(c, Cx: float, Cy: float, h_label: str | None):
    A, B = np.array((0.0, 0.0)), np.array((1.8, 0.0))
    C, G = np.array((Cx, Cy)), np.array((Cx, -Cy))
    c.segment((min(Cx, 0.0) - 0.3, 0.0), (2.1, 0.0), color="muted", width=0.5)
    tri(c, A, B, C, fill=FILL)
    tri(c, A, B, G, fill=FILL2)
    c.segment(C, G, color="series3", dash="dashed")
    c.equal_marks(A, C, 1)
    c.equal_marks(A, G, 1)
    c.equal_marks(B, C, 2)
    c.equal_marks(B, G, 2)
    names(c, {"C": C, "G": G}, centre=(0.9, 0.0))
    # The thin line AB runs on past A and B, so their names go above it: B in the middle of the angle between
    # the line and BC, A in the middle of the wider one of the two angles that AC makes with the line.
    aC = math.degrees(math.atan2(C[1] - A[1], C[0] - A[0]))
    aB = math.degrees(math.atan2(C[1] - B[1], C[0] - B[0]))
    c.label(A, "A", pos=(aC + 180) / 2 if aC < 90 else aC / 2, gap=2.4)
    c.label(B, "B", pos=aB / 2, gap=2.4)
    H = np.array((Cx, 0.0))
    if h_label:
        c.point(H, r=1.4)
        c.label(H, h_label, pos="below right" if Cx > 0.0 else "below left", gap=2)
    check("AG = AC", dist(A, G), dist(A, C))
    check("BG = BC", dist(B, G), dist(B, C))


ALT_CGR_SSS = ("Each panel: A and B on a horizontal line, shaded ABC above, mirror image ABG below; one tick on AC, "
               "AG, two on BC, BG; CG dashed, vertical. (b) C and G directly above and below A. (c) C and G left of "
               "A.")


@figure("s16-cgr-sss", size=(FULL, 1.9), panels=3, alt=ALT_CGR_SSS)
def sss(a, b, c):
    sss_case(a, 1.15, 1.0, "H")
    sss_case(b, 0.0, 1.0, None)
    sss_case(c, -0.55, 0.95, "H")
    a.caption = "$H$ between $A$ and $B$"
    b.caption = "$H = A$"
    c.caption = "$H$ beyond $A$"
