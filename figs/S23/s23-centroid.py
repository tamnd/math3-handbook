"""S23, Chapter 1, fig:centroid (04-combinations.md, thm:medians-meet).

The three medians of a triangle meet at one point G, two thirds of the way from each vertex to the
midpoint of the opposite side. Method: G = (A + B + C)/3; the script checks that the point two thirds of
the way along each median is G.
"""

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

P = {"A": (0.0, 0.0), "B": (5.2, 0.5), "C": (1.7, 3.6)}


ALT = ("A triangle ABC with the midpoints M A, M B and M C of its sides. The three segments from the vertices to "
       "the midpoints of the opposite sides all pass through one marked point G inside the triangle.")


@figure("s23-centroid", alt=ALT)
def tikz(_canvas) -> str:
    f = lambda q: f"({q[0]:.3f},{q[1]:.3f})"
    mid = lambda a, b: ((P[a][0] + P[b][0]) / 2, (P[a][1] + P[b][1]) / 2)
    M = {"A": mid("B", "C"), "B": mid("C", "A"), "C": mid("A", "B")}
    G = (sum(x for x, _ in P.values()) / 3, sum(y for _, y in P.values()) / 3)
    for k in P:
        g = (P[k][0] + 2 / 3 * (M[k][0] - P[k][0]), P[k][1] + 2 / 3 * (M[k][1] - P[k][1]))
        assert abs(g[0] - G[0]) < 1e-9 and abs(g[1] - G[1]) < 1e-9
    out = [STYLE, rf"\filldraw[fill=accent!10, draw=ink, line width=0.6pt] {f(P['A'])} -- {f(P['B'])} -- {f(P['C'])} -- cycle;"]
    for k in P:
        out.append(rf"\draw[constr] {f(P[k])} -- {f(M[k])};")
    where = {"A": "below left", "B": "below right", "C": "above"}
    mwhere = {"A": "above right", "B": "above left", "C": "below"}
    names = {"A": "M_A", "B": "M_B", "C": "M_C"}
    for k in P:
        out.append(rf"\node[{where[k]}, lbl] at {f(P[k])} {{${k}$}};")
        out.append(rf"\fill[ink] {f(M[k])} circle (1.4pt) node[{mwhere[k]}, lbl] {{${names[k]}$}};")
    out.append(rf"\fill[accent] {f(G)} circle (2.2pt) node[accent, below right=1pt] {{$G$}};")
    return "\n".join(out)
