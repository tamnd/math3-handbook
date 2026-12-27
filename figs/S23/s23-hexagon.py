"""S23, Chapter 1, fig:hexagon (exercises.md, exr:hexagon-vectors).

A regular hexagon ABCDEF with centre O, and the two vectors u = OA and v = OB. Method: vertex k is at angle
60 k degrees from A, counterclockwise; the script checks that OA + OC = OB, the fact that the solution uses.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

R = 1.9
NAMES = "ABCDEF"


ALT = ("A regular hexagon with the corners A, B, C, D, E and F and the centre O, which is joined to all corners. "
       "Two coloured arrows go from O, u to A and v to the next corner B.")


@figure("s23-hexagon", alt=ALT)
def tikz(_canvas) -> str:
    V = {n: (R * math.cos(math.radians(60 * k - 30)), R * math.sin(math.radians(60 * k - 30)))
         for k, n in enumerate(NAMES)}
    s = (V["A"][0] + V["C"][0], V["A"][1] + V["C"][1])
    assert math.dist(s, V["B"]) < 1e-12
    f = lambda p: f"({p[0]:.3f},{p[1]:.3f})"
    out = [STYLE, r"\draw[ink, line width=0.6pt] " + " -- ".join(f(V[n]) for n in NAMES) + " -- cycle;"]
    for n in NAMES:
        if n not in "AB":
            out.append(rf"\draw[constr] (0,0) -- {f(V[n])};")
    out += [rf"\draw[vec, accent] (0,0) -- {f(V['A'])} node[pos=0.55, below, lbl] {{$\mathbf{{u}}$}};",
            rf"\draw[vec, accent] (0,0) -- {f(V['B'])} node[pos=0.5, above left, lbl] {{$\mathbf{{v}}$}};",
            r"\fill[ink] (0,0) circle (1.5pt) node[left=7pt, lbl] {$O$};"]
    for k, n in enumerate(NAMES):
        ang = 60 * k - 30
        x, y = V[n]
        out.append(rf"\node[lbl] at ({x + 0.32 * math.cos(math.radians(ang)):.3f},{y + 0.32 * math.sin(math.radians(ang)):.3f}) {{${n}$}};")
    return "\n".join(out)
