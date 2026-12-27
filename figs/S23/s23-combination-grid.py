"""S23, Chapter 1, fig:combination-grid (04-combinations.md, thm:two-directions).

Two vectors u and v that are not parallel make a slanted grid. The vector w = 2u + 1.5v is the diagonal
of the parallelogram with sides 2u and 1.5v. Method: grid lines are the points a u + b v with a or b fixed;
the script checks that u and v are not parallel (nonzero determinant).
"""

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

U = (1.5, 0.35)
V = (0.45, 1.15)
A, B = 2.0, 1.5


ALT = ("A slanted grid made by the directions of two vectors u and v from the point O. A dashed path goes along 2u "
       "and then along 1.5 v, and the arrow w goes from O straight to its end. The parallelogram with the diagonal "
       "w is tinted.")


@figure("s23-combination-grid", alt=ALT)
def tikz(_canvas) -> str:
    assert abs(U[0] * V[1] - U[1] * V[0]) > 0.5
    p = lambda a, b: (a * U[0] + b * V[0], a * U[1] + b * V[1])
    f = lambda q: f"({q[0]:.2f},{q[1]:.2f})"
    out = [STYLE]
    for a in range(-1, 5):
        out.append(rf"\draw[constr, muted!60] {f(p(a, -0.6))} -- {f(p(a, 2.6))};")
    for b in range(0, 3):
        out.append(rf"\draw[constr, muted!60] {f(p(-1.3, b))} -- {f(p(4.3, b))};")
    W = p(A, B)
    out += [
        rf"\fill[accent!10] {f(p(0, 0))} -- {f(p(A, 0))} -- {f(W)} -- {f(p(0, B))} -- cycle;",
        rf"\draw[vec, ink] {f(p(0, 0))} -- {f(p(1, 0))} node[midway, below, lbl] {{$\mathbf{{u}}$}};",
        rf"\draw[vec, ink] {f(p(0, 0))} -- {f(p(0, 1))} node[midway, left, lbl] {{$\mathbf{{v}}$}};",
        rf"\draw[vec, ink, dashed] {f(p(1, 0))} -- {f(p(A, 0))};",
        rf"\draw[vec, ink, dashed] {f(p(A, 0))} -- {f(W)} node[midway, right, lbl] {{$1.5\,\mathbf{{v}}$}};",
        rf"\node[below, lbl] at {f(p(A * 0.75, 0))} {{$2\mathbf{{u}}$}};",
        rf"\draw[vec, accent] {f(p(0, 0))} -- {f(W)};",
        rf"\node[accent, above left, lbl] at {f(p(A * 0.5, B * 0.5))} {{$\mathbf{{w}}$}};",
        rf"\fill[ink] {f(p(0, 0))} circle (1.6pt) node[below left, lbl] {{$O$}};",
    ]
    return "\n".join(out)
