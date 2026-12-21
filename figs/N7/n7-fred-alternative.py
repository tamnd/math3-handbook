"""N7, Chapter 9, fig:fred-alternative. The two cases of the Fredholm alternative, as a diagram.

Each panel draws the space X twice, as the domain and the target of z - T, with an arrow between. In the first case
the kernel is {0} and the range is all of X, shaded. In the second case the kernel is a subspace of dimension n,
drawn as a line through 0, and the range is a closed subspace of codimension n, drawn as a line through 0 in the
target, with a direction outside it. The functionals that vanish on the range form the kernel of z - T'. The
diagram is schematic; the program only checks that the drawn lines pass through the centres of the boxes.
"""

from mhb.figlib import FULL, figure, tint

W, H, GAP = 2.4, 1.6, 1.1
DOM = (0.0, 0.0)
TGT = (W + GAP, 0.0)


def centre(b):
    return (b[0] + W / 2, b[1] + H / 2)


def through(b, dx, dy):
    cx, cy = centre(b)
    return (cx - dx, cy - dy), (cx + dx, cy + dy)


p, q = through(DOM, 0.7, 0.45)
assert abs((p[0] + q[0]) / 2 - W / 2) < 1e-12 and abs((p[1] + q[1]) / 2 - H / 2) < 1e-12

ALT = ("Two diagrams. In each, two rounded boxes stand for the space X, and an arrow labelled z - T goes from the "
       "left box to the right box. Left diagram: the left box has only the point 0 marked as the kernel, and the "
       "right box is shaded, since the range is all of X. Right diagram: the left box has a line through 0, the "
       "kernel of dimension n; the right box has a line through 0, the closed range, and an arrow out of it marked "
       "codimension n, with the note that the functionals vanishing on the range form the kernel of z - T'.")


def boxes(c, shade):
    for b in (DOM, TGT):
        if shade and b is TGT:
            c.rounded_rect(b[0], b[1], b[0] + W, b[1] + H, 0.25, color="accent", width=0.8,
                           fill=tint("accent", 0.85))
        else:
            c.rounded_rect(b[0], b[1], b[0] + W, b[1] + H, 0.25, color="ink", width=0.6)
        c.label((b[0] + 0.25, b[1] + H - 0.25), "X", pos="center", size="footnotesize")
    c.arrow((W + 0.15, H / 2), (W + GAP - 0.15, H / 2), color="ink", width=0.7)
    c.label((W + GAP / 2, H / 2), "z - T", pos="above", size="scriptsize", gap=3)
    for b in (DOM, TGT):
        c.point(centre(b), r=1.3)


@figure("n7-fred-alternative", size=(FULL, 1.7), panels=2, share=True, aspect="equal", alt=ALT)
def alternative(left, right):
    boxes(left, True)
    left.label(centre(DOM), r"\ker = \{0\}", pos="below", size="scriptsize", gap=3)
    left.label(centre(TGT), r"\operatorname{ran} = X", pos="below", size="scriptsize", gap=3, color="accent")
    left.caption = "injective and onto"
    boxes(right, False)
    a, b = through(DOM, 0.45, 0.45)
    right.segment(a, b, color="accent", width=1.2)
    right.label(b, r"\ker", pos="right", size="scriptsize", color="accent", gap=3)
    a, b = through(TGT, 0.8, -0.25)
    right.segment(a, b, color="accent", width=1.2)
    right.label(a, r"\operatorname{ran}", pos="below", size="scriptsize", color="accent", gap=4)
    cx, cy = centre(TGT)
    right.arrow((cx, cy), (cx + 0.1, cy + 0.5), color="muted", width=0.6)
    right.label((cx + 0.1, cy + 0.5), r"\operatorname{codim} n", pos="right", size="scriptsize", color="muted",
                gap=4)
    right.caption = r"$\dim \ker(z - T) = \dim \ker(z - T') = n$"
