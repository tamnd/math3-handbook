"""G4, Chapter 10, fig:drc-betti-table.

Bars of the Betti numbers b_0, ..., b_n of six compact connected manifolds, with the Euler characteristic under
each: S^1, S^2, T^2, the surface of genus 2, RP^2 and SO(3) = RP^3. The values are those of thm:drc-spheres,
prop:drc-torus, exr:drc-genus-two and prop:drc-projective.

The program checks that the row of each orientable manifold is symmetric, b_k = b_{n-k} (prop:drc-poincare-duality),
that the row of RP^2 is not, that chi = sum (-1)^k b_k gives 0, 2, 0, -2, 1, 0, and that chi = 0 for the odd
dimensions.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import BACK, tint

ROWS = [
    (r"S^1", [1, 1], True),
    (r"S^2", [1, 0, 1], True),
    (r"T^2", [1, 2, 1], True),
    (r"\Sigma_2", [1, 4, 1], True),
    (r"\mathbb{R}P^2", [1, 0, 0], False),
    (r"SO(3)", [1, 0, 0, 1], True),
]
CHI = [sum((-1) ** k * b for k, b in enumerate(bs)) for _, bs, _ in ROWS]
assert CHI == [0, 2, 0, -2, 1, 0]
for _, bs, orient in ROWS:
    assert (bs == bs[::-1]) == orient
    if len(bs) % 2 == 0:
        assert sum((-1) ** k * b for k, b in enumerate(bs)) == 0
W, GAP, H = 0.26, 0.55, 0.32
ALT = ("Six small bar charts side by side, for S 1, S 2, the torus, the surface of genus 2, the projective plane "
       "and SO 3. The bars give the Betti numbers: 1 1; 1 0 1; 1 2 1; 1 4 1; 1 0 0; and 1 0 0 1. Under each chart "
       "is its Euler characteristic: 0, 2, 0, minus 2, 1 and 0.")


@figure("g4-drc-betti-table", size=(FULL, 1.9), alt=ALT)
def betti(ax):
    x = 0.0
    ax.view(-0.3, 7.7, -1.0, 1.75)
    for (name, bs, _), chi in zip(ROWS, CHI):
        w = len(bs) * W
        ax.segment((x - 0.08, 0), (x + w + 0.08, 0), color="ink", width=0.5)
        for k, bk in enumerate(bs):
            x0 = x + k * W + 0.03
            if bk:
                ax.path([(x0, 0), (x0 + W - 0.06, 0), (x0 + W - 0.06, H * bk), (x0, H * bk)], color="series1",
                        width=0.5, fill=tint("series1", 0.75), closed=True, layer=BACK)
            ax.label((x0 + (W - 0.06) / 2, H * bk), str(bk), pos="above", size="scriptsize", gap=1.2)
            ax.label((x0 + (W - 0.06) / 2, 0), f"b_{k}", pos="below", size="scriptsize", gap=1.2, color="muted")
        ax.label((x + w / 2, -0.45), name, pos="center", size="footnotesize")
        ax.label((x + w / 2, -0.8), rf"\chi = {chi}", pos="center", size="footnotesize", color="series2")
        x += w + GAP
