"""A5, Chapter 2, fig:splf-x4-minus-2-roots. The four roots of x^4 - 2.

They are delta, i delta, -delta and -i delta with delta the real fourth root of 2, at the corners of a square on the
circle of radius delta. Multiplication by i carries each to the next. The program checks each point is a root.
"""

from mhb.figlib import figure

D = 2 ** 0.25
ROOTS = [D * 1j ** k for k in range(4)]
assert all(abs(z ** 4 - 2) < 1e-12 for z in ROOTS)
assert all(abs(ROOTS[(k + 1) % 4] - 1j * ROOTS[k]) < 1e-12 for k in range(4))
NAMES = [r"\delta", r"i\delta", r"-\delta", r"-i\delta"]

ALT = ("The complex plane with a dashed circle of radius the fourth root of 2 about 0. Four dots on it form a square: "
       "delta on the positive real axis, i delta on the positive imaginary axis, minus delta and minus i delta. A "
       "curved arrow marked times i turns from delta toward i delta.")


@figure("a5-splf-x4-minus-2-roots", size=(2.7, 2.6), alt=ALT)
def roots(c):
    c.axes(-1.6, 1.6, -1.5, 1.5, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
           zero="")
    c.circle((0, 0), D, color="muted", width=0.5, dash="dashed")
    pts = [(z.real, z.imag) for z in ROOTS]
    c.polygon(pts, color="accent", width=0.6, fill=None)
    for p, nm, pos in zip(pts, NAMES, ("below right", "above right", "below left", "below right")):
        c.point(p, nm, pos=pos, color="accent", r=2.4, lcolor="ink")
    c.arc((0, 0), 0.5, 15, 75, color="ink", width=0.5, arrow="->")
    c.label((0.5 * 0.7071, 0.5 * 0.7071), r"\cdot i", pos="above right", size="footnotesize", gap=2)
