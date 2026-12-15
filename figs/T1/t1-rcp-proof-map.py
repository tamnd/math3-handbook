"""T1, Chapter 4, fig:rcp-proof-map. The two proofs of quadratic reciprocity in this chapter.

The top row is the lattice proof: Gauss's lemma, then Eisenstein's lemma, then the count of lattice points in a
rectangle. The bottom row is the proof by Gauss sums: the Gauss sum g, the identity g^2 = p*, the q-th power of g
computed in two ways, and Euler's criterion. Both rows end in the law of quadratic reciprocity. The boxes carry the
section labels. The program checks that the two rows have the planned lengths.
"""

from mhb.figlib import FULL, figure, tint

TOP = ["Gauss's lemma", "Eisenstein's lemma", "lattice count"]
BOT = ["Gauss sum $g$", r"$g^2 = p^*$", r"$g^q$ two ways", "Euler's criterion"]
assert len(TOP) == 3 and len(BOT) == 4

ALT = ("Two rows of boxes joined by arrows. Top row: Gauss's lemma, Eisenstein's lemma, lattice count. Bottom row: "
       "Gauss sum g, g squared equals p star, g to the q computed two ways, Euler's criterion. Both rows end in "
       "arrows to a box on the right labelled quadratic reciprocity.")


@figure("t1-rcp-proof-map", size=(FULL, 1.5), alt=ALT)
def flow(c):
    w, h = 0.95, 0.2

    def box(x, y, s, col):
        c.rounded_rect(x - w / 2, y - h, x + w / 2, y + h, 0.06, color=col, width=0.6, fill=tint(col, 0.88))
        c.text((x, y), s, pos="center", size="scriptsize")

    dx = 1.12
    for i, s in enumerate(TOP):
        box(i * dx + dx / 2, 0.45, s, "series1")
        if i:
            c.arrow(((i - 1) * dx + dx / 2 + w / 2, 0.45), (i * dx + dx / 2 - w / 2, 0.45), color="muted", width=0.6)
    for i, s in enumerate(BOT):
        box(i * dx, -0.45, s, "series2")
        if i:
            c.arrow(((i - 1) * dx + w / 2, -0.45), (i * dx - w / 2, -0.45), color="muted", width=0.6)
    xr = 4 * dx + 0.05
    c.rounded_rect(xr - 0.5, -0.25, xr + 0.5, 0.25, 0.06, color="ink", width=0.8, fill=tint("series3", 0.85))
    c.text((xr, 0.06), "quadratic", pos="center", size="scriptsize")
    c.text((xr, -0.1), "reciprocity", pos="center", size="scriptsize")
    c.arrow((2 * dx + dx / 2 + w / 2, 0.45), (xr - 0.3, 0.25), color="muted", width=0.6)
    c.arrow((3 * dx + w / 2, -0.45), (xr - 0.3, -0.25), color="muted", width=0.6)
