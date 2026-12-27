"""S23, Chapter 1, fig:parallelogram (02-adding-arrows.md, prop:parallelogram-rule).

Two arrows from O span a parallelogram OACB; its diagonal from O is u + v, and the two paths around it show
u + v = v + u. Method: C = A + B (with O at the origin); the script checks that the diagonals OC and AB have
the same midpoint, the test of prop:equal-arrows-midpoint.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

U = (3.4, 0.8)
V = (1.1, 2.4)


def side_label(p, q, text, d=0.3, side=1, col="ink"):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return rf"\node[{col}] at ({mx - side * d * dy / n:.2f},{my + side * d * dx / n:.2f}) {{{text}}};"


ALT = ("A tinted parallelogram with the corners O, A, C and B. The arrows u from O to A and v from O to B are "
       "solid. Dashed arrows repeat v from A to C and u from B to C. The coloured diagonal arrow from O to C is "
       "marked u plus v.")


@figure("s23-parallelogram", alt=ALT)
def tikz(_canvas) -> str:
    O = (0.0, 0.0)
    A, B = U, V
    C = (U[0] + V[0], U[1] + V[1])
    assert ((O[0] + C[0]) / 2, (O[1] + C[1]) / 2) == ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    return "\n".join([
        STYLE,
        rf"\fill[accent!10] {O} -- {A} -- {C} -- {B} -- cycle;",
        rf"\draw[vec, ink] {O} -- {A};",
        rf"\draw[vec, ink] {O} -- {B};",
        rf"\draw[vec, muted, dashed] {A} -- {C};",
        rf"\draw[vec, muted, dashed] {B} -- {C};",
        rf"\draw[vec, accent] {O} -- {C};",
        side_label(O, A, r"$\mathbf{u}$", side=-1),
        side_label(O, B, r"$\mathbf{v}$"),
        side_label(A, C, r"$\mathbf{v}$", side=-1),
        side_label(B, C, r"$\mathbf{u}$"),
        side_label(O, C, r"$\mathbf{u} + \mathbf{v}$", d=0.5, side=-1, col="accent"),
        rf"\node[below left, lbl] at {O} {{$O$}};",
        rf"\node[below right, lbl] at {A} {{$A$}};",
        rf"\node[above left, lbl] at {B} {{$B$}};",
        rf"\node[above right, lbl] at {C} {{$C$}};",
    ])
