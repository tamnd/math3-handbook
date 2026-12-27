"""S23, milestone check, fig:s23-mile-parallelogram (99-back/01-s23-milestone-check.md, question 1).

A parallelogram ABCD with u = AB and v = AD, and the midpoint M of the side CD. Method: C = B + D - A and
M = (C + D) / 2 from the coordinates of A, B and D; the script checks that the diagonals AC and BD have the same
midpoint and that AM = v + u / 2, the answer of the question.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures: vectors 0.8 pt, construction 0.4 pt, one accent colour with a light tint.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, lbl/.style={inner sep=1.8pt}}")

A = (0.0, 0.0)
B = (3.6, 0.0)
D = (1.2, 2.2)


def side_label(p, q, text, d=0.3, side=1, col="ink"):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return rf"\node[{col}] at ({mx - side * d * dy / n:.2f},{my + side * d * dx / n:.2f}) {{{text}}};"


ALT = ("A tinted parallelogram ABCD. The arrow u goes along the bottom side from A to B, and the arrow v goes from "
       "A up to D. A dot M marks the middle of the top side between D and C.")


@figure("s23-mile-parallelogram", alt=ALT)
def tikz(_canvas) -> str:
    C = (B[0] + D[0] - A[0], B[1] + D[1] - A[1])
    M = ((C[0] + D[0]) / 2, (C[1] + D[1]) / 2)
    u = (B[0] - A[0], B[1] - A[1])
    v = (D[0] - A[0], D[1] - A[1])
    assert ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2) == ((B[0] + D[0]) / 2, (B[1] + D[1]) / 2)
    assert math.isclose(M[0] - A[0], v[0] + u[0] / 2) and math.isclose(M[1] - A[1], v[1] + u[1] / 2)
    return "\n".join([
        STYLE,
        rf"\fill[accent!10] {A} -- {B} -- {C} -- {D} -- cycle;",
        rf"\draw[constr] {B} -- {C} -- {D};",
        rf"\draw[vec, ink] {A} -- {B};",
        rf"\draw[vec, ink] {A} -- {D};",
        rf"\fill[ink] ({M[0]:.2f},{M[1]:.2f}) circle (0.06);",
        side_label(A, B, r"$\mathbf{u}$", side=-1),
        side_label(A, D, r"$\mathbf{v}$"),
        rf"\node[below left, lbl] at {A} {{$A$}};",
        rf"\node[below right, lbl] at {B} {{$B$}};",
        rf"\node[above right, lbl] at {C} {{$C$}};",
        rf"\node[above left, lbl] at {D} {{$D$}};",
        rf"\node[above, lbl] at ({M[0]:.2f},{M[1]:.2f}) {{$M$}};",
    ])
