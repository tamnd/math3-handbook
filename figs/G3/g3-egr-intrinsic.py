"""G3, Chapter 7, fig:egr-intrinsic.

A diagram of the quantities of a surface. Left of the dashed line: the intrinsic ones, computed from E, F, G
(lengths, angles and areas by the formulas of Chapter 4, the Christoffel symbols by prop:egr-christoffel-formulas,
K by the Gauss equation eq:egr-gauss). Right: the extrinsic ones, which need e, f, g as well (the shape operator of
thm:gmap-weingarten, the principal and mean curvatures, the normal curvature and the special curves). K has two
arrows into it: K = det W from the right and the Gauss equation from the left.

The method: the program draws the boxes and arrows from a list of nodes and edges, and checks that each arrow that
ends at an intrinsic node either starts at an intrinsic node or is the arrow det W -> K, so the left side is closed
under its own formulas apart from that one bridge.
"""

from mhb.figlib import FULL, figure

NODES = {
    "EFG": ((2.7, 3.9), r"$E,\ F,\ G$", "left"),
    "len": ((1.25, 2.3), r"lengths, angles, areas", "left"),
    "gam": ((3.9, 2.3), r"$\Gamma^k_{ij}$", "left"),
    "K": ((3.9, 0.6), r"$K$", "left"),
    "efg": ((8.6, 3.9), r"$\mathbf{N}$; $e,\ f,\ g$", "right"),
    "W": ((8.6, 2.3), r"$W = -d\mathbf{N}$", "right"),
    "kH": ((7.3, 0.6), r"$k_1,\ k_2,\ H$", "right"),
    "curves": ((9.9, 0.6), r"$\kappa_n$, special curves", "right"),
}
EDGES = [("EFG", "len", ""), ("EFG", "gam", ""), ("gam", "K", r"\text{Gauss equation}"), ("EFG", "W", ""),
         ("efg", "W", ""), ("W", "kH", ""), ("W", "curves", ""), ("W", "K", r"\det")]
for a, b, _ in EDGES:
    if NODES[b][2] == "left":
        assert NODES[a][2] == "left" or (a, b) == ("W", "K")
ALT = ("A diagram split by a dashed vertical line. On the left, under the word intrinsic, a box E, F, G has arrows "
       "down to a box of lengths, angles and areas and to a box of Christoffel symbols, which has an arrow down to a "
       "box K. On the right, under the word extrinsic, a box with the normal and e, f, g has an arrow down to the "
       "shape operator W, which has arrows to a box of principal and mean curvatures, to a box of normal curvature "
       "and special curves, and across the line to K. An arrow also runs from E, F, G to W.")
HH = 0.32
WIDE = {"len": 1.45, "curves": 1.3}


def half_width(key):
    return WIDE.get(key, 1.0)


def box_edge(a, b):
    """The point where the segment from the centre of the box a toward the centre of b leaves the box a."""
    p, q = NODES[a][0], NODES[b][0]
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = min(half_width(a) / abs(dx) if dx else 1e9, HH / abs(dy) if dy else 1e9)
    return (p[0] + t * dx, p[1] + t * dy)


@figure("g3-egr-intrinsic", size=(FULL, 2.4), alt=ALT)
def diagram(ax):
    ax.segment((5.75, -0.1), (5.75, 4.7), color="muted", dash="dashed")
    ax.text((2.7, 4.75), r"\textbf{intrinsic}", size="small")
    ax.text((8.6, 4.75), r"\textbf{extrinsic}", size="small")
    for key, (p, words, side) in NODES.items():
        color = "series1" if side == "left" else "series2"
        w = half_width(key)
        ax.rounded_rect(p[0] - w, p[1] - HH, p[0] + w, p[1] + HH, 0.12, color=color, width=0.6,
                        fill=f"{color}!12")
        ax.text(p, words, size="footnotesize")
    for a, b, lab in EDGES:
        ax.arrow(box_edge(a, b), box_edge(b, a), color="ink", width=0.6, label=lab or None, at=0.5,
                 pos="above" if (a, b) == ("W", "K") else "left")
