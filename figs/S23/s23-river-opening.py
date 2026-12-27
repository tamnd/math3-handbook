"""S23, Chapter 1, fig:river-opening (index.md, the opening figure).

A boat heads straight across a river at 4 km/h while the water flows at 3 km/h. After one hour the boat is
4 km across and 3 km downstream of its start P. Method: the end point Q is the sum of the two moves; the
script checks that its distance from P is sqrt(4^2 + 3^2) = 5.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

ACROSS = 4.0     # km/h, the speed of the boat in still water, straight across
CURRENT = 3.0    # km/h, the speed of the river
S = 0.9          # cm of the picture for 1 km


ALT = ("A river between two level banks; small arrows show that the water flows to the right. From the point P on "
       "the lower bank an arrow 4 goes straight across. A dashed arrow 3 goes on along the upper bank to the point "
       "Q. The coloured arrow from P to Q has the length 5.")


@figure("s23-river-opening", alt=ALT)
def tikz(_canvas) -> str:
    a, c = ACROSS * S, CURRENT * S
    total = math.hypot(ACROSS, CURRENT)
    assert abs(total - 5.0) < 1e-12
    w = 7.2
    out = [
        STYLE,
        rf"\fill[accent!10] (-1.2,0) rectangle ({w},{a});",
        rf"\draw[constr] (-1.2,0) -- ({w},0);",
        rf"\draw[constr] (-1.2,{a}) -- ({w},{a});",
    ]
    for y in (0.25 * a, 0.5 * a, 0.75 * a):
        for x in (4.6, 5.9):
            out.append(rf"\draw[constr, -{{Stealth[length=4pt]}}] ({x},{y:.3f}) -- ({x + 0.7},{y:.3f});")
    out += [
        rf"\draw[vec, ink] (0,0) -- (0,{a}) node[midway, left, lbl] {{$4$}};",
        rf"\draw[vec, ink, dashed] (0,{a}) -- ({c},{a}) node[midway, above, lbl] {{$3$}};",
        rf"\draw[vec, accent] (0,0) -- ({c},{a});",
        rf"\node[accent, right] at ({c / 2 + 0.1},{a / 2 - 0.2}) {{${total:g}$}};",
        r"\fill[ink] (0,0) circle (1.6pt) node[below, lbl] {$P$};",
        rf"\fill[ink] ({c},{a}) circle (1.6pt) node[above right, lbl] {{$Q$}};",
    ]
    return "\n".join(out)
