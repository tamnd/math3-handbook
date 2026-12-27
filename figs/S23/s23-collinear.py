"""S23, Chapter 1, fig:collinear (03-stretching-arrows.md, prop:collinear-points).

The points of the line AB are the points C with AC = t AB. Here t = 2.5 for C and t = -1 for D. The point
P is off the line, and no multiple of AB reaches it. Method: C and D are A + t (B - A); the script checks
that P is off the line by a nonzero cross product.
"""

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

A = (0.0, 0.0)
D_AB = (1.5, 0.55)
TS = {"B": 1.0, "C": 2.5, "D": -1.0}
P = (2.2, 1.9)


ALT = ("A slanted line with the points D, A, B and C in this order. Arrows go along the line from A to B, from A "
       "on to C, and from A back to D. A dashed arrow goes from A to a point P that does not lie on the line.")


@figure("s23-collinear", alt=ALT)
def tikz(_canvas) -> str:
    pt = {k: (A[0] + t * D_AB[0], A[1] + t * D_AB[1]) for k, t in TS.items()}
    assert abs((P[0] - A[0]) * D_AB[1] - (P[1] - A[1]) * D_AB[0]) > 0.5
    lo, hi = -1.6, 3.1
    f = lambda p: f"({p[0]:.2f},{p[1]:.2f})"
    out = [
        STYLE,
        rf"\draw[constr] {f((lo * D_AB[0], lo * D_AB[1]))} -- {f((hi * D_AB[0], hi * D_AB[1]))};",
        rf"\draw[vec, accent] {f(A)} -- {f(pt['C'])};",
        rf"\draw[vec, ink] {f(A)} -- {f(pt['B'])};",
        rf"\draw[vec, accent] {f(A)} -- {f(pt['D'])};",
        rf"\draw[vec, muted, dashed] {f(A)} -- {f(P)};",
    ]
    for k, p in [("A", A)] + list(pt.items()):
        out.append(rf"\fill[ink] {f(p)} circle (1.6pt) node[below right, lbl] {{${k}$}};")
    out.append(rf"\fill[ink] {f(P)} circle (1.6pt) node[above right, lbl] {{$P$}};")
    return "\n".join(out)
