"""S23, Chapter 1, fig:difference (02-adding-arrows.md, prop:difference-from-one-point).

With u = OA and v = OB drawn from one point O, the difference u - v is the arrow from B to A. Method: the
arrow from B to A has steps A - B; the script checks that v + (A - B) = u.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

U = (3.6, 0.9)
V = (1.1, 2.4)


def side_label(p, q, text, d=0.3, side=1, col="ink"):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    return rf"\node[{col}] at ({mx - side * d * dy / n:.2f},{my + side * d * dx / n:.2f}) {{{text}}};"


ALT = ("Two arrows from the point O: u ends at A and v ends at B. A coloured arrow from B to A is marked u minus "
       "v.")


@figure("s23-difference", alt=ALT)
def tikz(_canvas) -> str:
    O = (0.0, 0.0)
    d = (U[0] - V[0], U[1] - V[1])
    assert math.dist((V[0] + d[0], V[1] + d[1]), U) < 1e-12
    return "\n".join([
        STYLE,
        rf"\draw[vec, ink] {O} -- {U};",
        rf"\draw[vec, ink] {O} -- {V};",
        rf"\draw[vec, accent] {V} -- {U};",
        side_label(O, U, r"$\mathbf{u}$", side=-1),
        side_label(O, V, r"$\mathbf{v}$"),
        side_label(V, U, r"$\mathbf{u} - \mathbf{v}$", d=0.55, col="accent"),
        rf"\node[below left, lbl] at {O} {{$O$}};",
        rf"\node[right, lbl] at {U} {{$A$}};",
        rf"\node[above, lbl] at {V} {{$B$}};",
    ])
