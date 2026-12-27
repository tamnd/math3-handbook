"""S23, Chapter 1, fig:river-upstream (04-combinations.md, the answer to the opening question).

To land straight across, the boat heads upstream. The heading h has length 4 and the current c has
length 3, to the right; h + c points straight across, with length sqrt(16 - 9) = sqrt(7). Method: h is
(-3, sqrt(7)); the script checks that its length is 4 and that h + c has no sideways part.
"""
import math

from mhb.figlib import figure  # noqa: E402

# The look of the S23 figures until mhb.figlib lands: vectors 0.8 pt, construction 0.4 pt, curves 1.2 pt,
# one accent colour with a light tint for regions, grey (muted) for construction, ink for the rest.
STYLE = (r"\tikzset{vec/.style={-{Stealth[length=6pt,width=4.6pt]}, line width=0.8pt},"
         r" constr/.style={draw=muted, line width=0.4pt}, curve/.style={line width=1.2pt},"
         r" lbl/.style={inner sep=1.8pt}, panelcap/.style={font=\small, anchor=north}}")

SPEED, CURRENT, S = 4.0, 3.0, 0.9


ALT = ("A river between two level banks that flows to the right. From the point P on the lower bank the arrow h "
       "goes across up to the left. A dashed arrow c goes from its end to the right along the upper bank. The "
       "coloured arrow h plus c goes from P straight across.")


@figure("s23-river-upstream", alt=ALT)
def tikz(_canvas) -> str:
    up = math.sqrt(SPEED ** 2 - CURRENT ** 2)
    H = (-CURRENT * S, up * S)
    T = (H[0] + CURRENT * S, H[1])
    assert abs(math.hypot(-CURRENT, up) - SPEED) < 1e-12 and abs(T[0]) < 1e-12
    w = 3.2
    return "\n".join([
        STYLE,
        rf"\fill[accent!10] (-3.6,0) rectangle ({w},{T[1]:.3f});",
        rf"\draw[constr] (-3.6,0) -- ({w},0);",
        rf"\draw[constr] (-3.6,{T[1]:.3f}) -- ({w},{T[1]:.3f});",
        rf"\draw[constr, -{{Stealth[length=4pt]}}] (1.6,{T[1] / 2:.3f}) -- (2.4,{T[1] / 2:.3f});",
        rf"\draw[vec, ink] (0,0) -- ({H[0]:.3f},{H[1]:.3f}) node[midway, below left, lbl] {{$\mathbf{{h}}$}};",
        rf"\draw[vec, ink, dashed] ({H[0]:.3f},{H[1]:.3f}) -- (0,{T[1]:.3f}) node[midway, below, lbl] {{$\mathbf{{c}}$}};",
        rf"\draw[vec, accent] (0,0) -- (0,{T[1]:.3f}) node[midway, right, lbl] {{$\mathbf{{h}} + \mathbf{{c}}$}};",
        r"\fill[ink] (0,0) circle (1.6pt) node[below, lbl] {$P$};",
    ])
