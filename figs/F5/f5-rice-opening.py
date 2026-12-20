"""F5, Chapter 7, fig:rice-opening. The map of the reductions of the chapter, all starting from the halting set K.

An arrow from a problem to another is a reduction proved or stated in the chapter. The first column holds the sets
that K reduces to directly: K_0 and Tot (prop:rice-k-k0, prop:rice-totality), Eq (prop:rice-equivalence), the
nontrivial index sets (thm:rice-rice), the modified correspondence problem (lem:rice-pcp-run), the word problem of
a semigroup (thm:rice-word-semigroups), the tile sets with no tiling (thm:rice-tiling) and validity
(thm:rice-church). The second and third columns go on from there: the correspondence problem itself
(alg:rice-tm-to-pcp), mortal matrices (thm:rice-mortality) and the word problem of a group (thm:rice-word-groups).
The results that the chapter states without proof are drawn dashed; the program checks that there are three.
"""

from f5kit import box

from mhb.figlib import FULL, figure, tint

FIRST = [  # (label, math?, proved?)
    ("K_0", True, True),
    (r"\mathrm{Tot}", True, True),
    (r"\mathrm{Eq}", True, True),
    ("nontrivial index sets", False, True),
    ("modified correspondence problem", False, True),
    ("equal words in a semigroup", False, True),
    ("tile sets with no tiling", False, False),
    ("valid sentences", False, True),
]
NEXT = {4: [("correspondence problem", True), ("mortal sets of matrices", False)],
        5: [("equal words in a group", False)]}
assert sum(1 for f in FIRST if not f[2]) + sum(1 for v in NEXT.values() for n in v if not n[1]) == 3

ALT = ("A box K on the left with eight arrows to a column of boxes: K_0, Tot, Eq, nontrivial index sets, the "
       "modified correspondence problem, equal words in a semigroup, tile sets with no tiling (dashed) and valid "
       "sentences. From the modified correspondence problem an arrow leads to the correspondence problem and from "
       "there to mortal sets of matrices (dashed). From equal words in a semigroup an arrow leads to equal words in "
       "a group (dashed).")

DY, H = 0.42, 0.15
X1, W1 = 1.3, 2.6       # the first column
X2, W2 = 4.4, 2.2       # the second
X3, W3 = 7.1, 2.0       # the third


def node(c, x, w, y, text, math, proved):
    if proved:
        box(c, x, y - H, x + w, y + H, text, size="scriptsize", math=math)
    else:
        c.rounded_rect(x, y - H, x + w, y + H, 0.08, color="muted", width=0.6, dash="dashed", fill="white")
        c.label((x + w / 2, y), text, pos="center", size="scriptsize", math=math, color="muted")


@figure("f5-rice-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    c.view(-0.1, X3 + W3 + 0.1, -DY * 7.5 - 0.05, 0.25)
    yk = -DY * 3.5
    box(c, 0.0, yk - 0.22, 0.6, yk + 0.22, "K", accent=True, size="small", math=True)
    for i, (text, math, proved) in enumerate(FIRST):
        y = -DY * i
        node(c, X1, W1, y, text, math, proved)
        c.arrow((0.6, yk + 0.15 * (3.5 - i) / 3.5), (X1, y), width=0.5,
                color="accent" if proved else "muted", dash="solid" if proved else "dashed")
    for i, nxt in NEXT.items():
        y, x0 = -DY * i, X1 + W1
        for k, (text, proved) in enumerate(nxt):
            x, w = (X2, W2) if k == 0 else (X3, W3)
            node(c, x, w, y, text, False, proved)
            c.arrow((x0, y), (x, y), width=0.5, color="accent" if proved else "muted",
                    dash="solid" if proved else "dashed")
            x0 = x + w
