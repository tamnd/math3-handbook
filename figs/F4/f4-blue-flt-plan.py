"""F4, Chapter 10, fig:blue-flt-plan. The top of the blueprint of the FLT project.

The nodes and arcs are those of Chapters 2 and 3 of the blueprint of Buzzard and Taylor [buzzard2026], read in
December 2026: Corollary 2.10 (FLT) uses 2.3, 2.5 and 2.9; 2.3 uses Lemmas 2.1 (n = 4, Fermat) and 2.2 (n = 3,
Euler); 2.9 uses Theorems 2.7 (Mazur) and 2.8 (rho is reducible); 2.7 and 2.8 use the Frey curve 2.6; Theorem 2.8
is proved in Chapter 3 from 3.3 (the rho of a Frey curve is hardly ramified) and 3.4 (hardly ramified implies
reducible), and 3.4 from 3.6 (lifting), 3.7 (compatible families) and 3.9 (the 3-adic case). Theorem 3.5 of the
blueprint, the step from 3.3 and 3.4 to 2.8, is drawn as part of 2.8, and the arc from 2.6 to 2.8 is left out,
since the path through 3.3 gives it. Grey: results known before 1990. Blue: results
that need the mathematics of the 1990s and later. White: definitions and short steps.
"""

from mhb.figlib import FULL, figure, style, tint

# name: (x, y, number, words, kind)
NODES = {
    "flt": (4.6, 3, "2.10", "FLT", "step"),
    "p5": (1.0, 2, "2.3", r"prime $p \ge 5$", "step"),
    "pkg": (4.6, 2, "2.5", "Frey package", "step"),
    "none": (8.2, 2, "2.9", "no Frey package", "step"),
    "small": (1.0, 1, "2.1, 2.2", r"$n = 4$, $n = 3$", "old"),
    "mazur": (6.0, 1, "2.7", "irreducible", "old"),
    "red": (10.0, 1, "2.8", "reducible", "new"),
    "hr": (7.2, 0, "3.3", "hardly ramified", "old"),
    "hrred": (11.2, 0, "3.4", r"h.\,r.\ $\Rightarrow$ reducible", "new"),
    "curve": (4.0, -1, "2.6", "Frey curve", "step"),
    "lift": (8.8, -1, "3.6", "lift", "new"),
    "family": (11.2, -1, "3.7", "family", "new"),
    "three": (13.6, -1, "3.9", "3-adic case", "new"),
}
USES = [("p5", "flt"), ("pkg", "flt"), ("none", "flt"), ("small", "p5"), ("mazur", "none"), ("red", "none"),
        ("curve", "mazur"), ("curve", "hr"), ("hr", "red"), ("hrred", "red"), ("lift", "hrred"),
        ("family", "hrred"), ("three", "hrred")]
for a, b in USES:
    assert NODES[a][1] < NODES[b][1], (a, b)
LOOK = {"old": dict(color="muted", fill=tint("muted", 0.75)), "new": dict(color="series1", fill=tint("series1", 0.7)),
        "step": dict(color="ink", fill="white")}
W, H = 2.0, 0.62

ALT = ("A graph of 13 boxes with arrows up. At the top, FLT (2.10) uses prime p at least 5 (2.3), Frey package (2.5) "
       "and no Frey package (2.9). The first uses the grey cases n = 4 and n = 3. No Frey package uses the grey "
       "box irreducible (2.7, Mazur) and the blue box reducible (2.8). Reducible uses the grey box hardly ramified "
       "(3.3) and the blue box hardly ramified implies reducible (3.4), which uses three blue boxes: lift (3.6), "
       "family (3.7) and 3-adic case (3.9). The white Frey curve (2.6) at the bottom feeds 2.7 and 3.3.")


def edge(n, m):
    """The points where the segment between the centres of n and m leaves their boxes."""
    (x0, y0), (x1, y1) = NODES[n][:2], NODES[m][:2]
    dx, dy = x1 - x0, y1 - y0
    t = min(W / 2 / abs(dx) if dx else 1e9, H / 2 / abs(dy) if dy else 1e9)
    return (x0 + t * dx, y0 + t * dy), (x1 - t * dx, y1 - t * dy)


@figure("f4-blue-flt-plan", size=(FULL, 2.5), alt=ALT)
def plan(c):
    for a, b in USES:
        p, q = edge(a, b)
        c.arrow(p, q, color="muted", width=style.CTRL)
    for n, (x, y, num, words, kind) in NODES.items():
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.08, width=style.CTRL, **LOOK[kind])
        c.text((x, y + 0.13), r"\textbf{" + num + "}", size="scriptsize")
        c.text((x, y - 0.13), words, size="scriptsize")
