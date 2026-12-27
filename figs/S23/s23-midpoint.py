"""S23, Chapter 1, fig:midpoint (04-combinations.md, prop:midpoint-vector).

The midpoint M of AB, seen from a point O: the arrow OM is half the diagonal of the parallelogram spanned
by OA and OB. Method: M = (A + B)/2 with O at the origin; the script checks that M is also the midpoint of
the diagonal from O.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

A = (3.6, 0.5)
B = (1.0, 2.6)


ALT = ("Arrows go from O to A and from O to B. Dashed sides complete the parallelogram with the fourth corner C. "
       "The segments AB and OC cross at the point M, and a coloured arrow goes from O to M, half of the way to C.")


@figure("s23-midpoint", alt=ALT)
def tikz(_canvas) -> str:
    O = (0.0, 0.0)
    C = (A[0] + B[0], A[1] + B[1])
    M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    assert math.dist(M, (C[0] / 2, C[1] / 2)) < 1e-12
    f = lambda p: f"({p[0]:.3f},{p[1]:.3f})"
    return "\n".join([
        STYLE,
        rf"\draw[constr, dashed] {f(A)} -- {f(C)} -- {f(B)};",
        rf"\draw[constr] {f(M)} -- {f(C)};",
        rf"\draw[ink, line width=0.6pt] {f(A)} -- {f(B)};",
        rf"\draw[vec, ink] {f(O)} -- {f(A)};",
        rf"\draw[vec, ink] {f(O)} -- {f(B)};",
        rf"\draw[vec, accent] {f(O)} -- {f(M)};",
        rf"\fill[ink] {f(M)} circle (1.5pt);",
        rf"\node[below left, lbl] at {f(O)} {{$O$}};",
        rf"\node[right, lbl] at {f(A)} {{$A$}};",
        rf"\node[above left, lbl] at {f(B)} {{$B$}};",
        rf"\node[right=7pt, lbl] at {f(M)} {{$M$}};",
        rf"\node[above right, lbl] at {f(C)} {{$C$}};",
    ])
