"""G4, Chapter 10, fig:drc-staircase.

The Mayer-Vietoris sequence of S^2 = U u V, with U and V the sphere without the north and the south pole. U and V
are diffeomorphic to R^2 and U n V is an annulus, so the dimensions are H^k(S^2): 1, 0, 1; H^k(U) + H^k(V): 2, 0, 0;
H^k(U n V): 1, 1, 0 for k = 0, 1, 2. The three rows are drawn as boxes with the dimensions, arrows alpha and beta in
each row, and the connecting map delta down to the next row.

The program checks exactness: the ranks of the maps in the order alpha_0, beta_0, delta_0, alpha_1, ... are found
from the left (rank = dim - rank of the incoming map) and must end at 0, with each rank between 0 and both
dimensions. It also checks that delta_1 has rank 1, an isomorphism R -> H^2(S^2).
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import BACK, tint

DIMS = [[1, 2, 1], [0, 0, 1], [1, 0, 0]]
SEQ = [d for row in DIMS for d in row]
RANKS = []
incoming = 0
for k, d in enumerate(SEQ):
    out = d - incoming
    nxt = SEQ[k + 1] if k + 1 < len(SEQ) else 0
    assert 0 <= out <= min(d, nxt)
    RANKS.append(out)
    incoming = out
assert RANKS[-1] == 0 and RANKS[5] == 1 and SEQ[5] == 1 and SEQ[6] == 1
HEAD = (r"H^k(S^2)", r"H^k(U) \oplus H^k(V)", r"H^k(U \cap V)")
XS = (0.0, 2.6, 5.2)
ALT = ("A grid of nine boxes in three rows, for the degrees 0, 1 and 2, and three columns headed H k of S 2, "
       "H k of U plus H k of V, and H k of U cap V. The boxes hold the dimensions 1, 2, 1 in the first row, "
       "0, 0, 1 in the second and 1, 0, 0 in the third. Arrows run left to right in each row, and a diagonal "
       "arrow labelled delta runs from the end of each row to the start of the next.")


@figure("g4-drc-staircase", size=(FULL, 2.2), alt=ALT)
def staircase(ax):
    ax.view(-1.4, 6.4, -2.85, 0.75)
    for x, h in zip(XS, HEAD):
        ax.label((x, 0.45), h, pos="center", size="footnotesize")
    for k, row in enumerate(DIMS):
        y = -0.25 - 1.0 * k
        ax.label((-1.05, y), f"k = {k}", pos="center", size="footnotesize", color="muted")
        for j, (x, d) in enumerate(zip(XS, row)):
            col = "series1" if d else "muted"
            ax.rounded_rect(x - 0.35, y - 0.22, x + 0.35, y + 0.22, 0.06, color=col, width=0.6,
                            fill=tint(col, 0.88), layer=BACK)
            ax.label((x, y), str(d), pos="center", size="footnotesize")
            if j < 2:
                ax.arrow((x + 0.45, y), (XS[j + 1] - 0.45, y), color="ink", width=0.6)
                ax.label(((x + XS[j + 1]) / 2, y), r"\alpha^*" if j == 0 else r"\beta^*", pos="above",
                         size="footnotesize", gap=1.5)
        if k < 2:
            col = "series2" if RANKS[3 * k + 2] else "muted"
            ax.arrow((XS[2] - 0.2, y - 0.27), (XS[0] + 0.2, y - 0.78), color=col, width=0.6, dash="dashed")
            ax.label((2.6, y - 0.52), r"\delta", pos="above", size="footnotesize", color=col, gap=1.2)
