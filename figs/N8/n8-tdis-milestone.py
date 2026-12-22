"""N8, Chapter 8, fig:tdis-milestone. The Fourier transform on four spaces.

The rows are S -> S, L^1 -> C_0, L^2 -> L^2 and S' -> S'. The grey lines are the
inclusions of S in L^1 and L^2, of L^1 and L^2 in S', and on the right of S in C_0 and of C_0 in S'.
The transform is a bijection in the rows S, L^2, S', and one to one but not onto for L^1.
No numbers are drawn.
"""

from mhb.figlib import FULL, figure

ALT = ("A diagram with four rows of arrows from left to right. The Schwartz space at the bottom goes to itself, the "
       "integrable functions go to the continuous functions that vanish at infinity, the square integrable functions "
       "go to themselves, and the tempered distributions at the top go to themselves. The three bijections have "
       "double arrows; the arrow from the integrable functions is single and marked not onto. Lines show that each "
       "side of the diagram is nested from the Schwartz space up to the tempered distributions.")

# name: (x, y) for the left copy; the right copy is mirrored about x = 3.6.
LEFT = {"S": (1.0, 0.0), "L2": (0.0, 1.1), "L1": (2.0, 1.75), "T": (1.0, 2.85)}


def mirror(p):
    return (7.2 - p[0], p[1])


@figure("n8-tdis-milestone", size=(FULL * 0.85, 2.6), alt=ALT)
def milestone(c):
    names = {"S": (r"\mathcal{S}", r"\mathcal{S}"), "L2": ("L^2", "L^2"), "L1": ("L^1", "C_0"),
             "T": (r"\mathcal{S}'", r"\mathcal{S}'")}
    right = {k: mirror(p) for k, p in LEFT.items()}
    for side in (LEFT, right):
        for a, b in (("S", "L1"), ("S", "L2"), ("L1", "T"), ("L2", "T")):
            (x0, y0), (x1, y1) = side[a], side[b]
            d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            u, v = (x1 - x0) / d * 0.3, (y1 - y0) / d * 0.3
            c.segment((x0 + u, y0 + v), (x1 - u, y1 - v), color="muted", width=0.7)
    for k, (l, r) in names.items():
        c.label(LEFT[k], l, pos="center", color="accent" if k == "T" else "ink")
        c.label(right[k], r, pos="center", color="accent" if k == "T" else "ink")
        x0, y = LEFT[k]
        both = k != "L1"
        c.arrow((x0 + 0.35, y), (right[k][0] - 0.35, y), color="accent" if k == "T" else "ink", width=1.0, both=both)
    c.label((3.6, 2.85), r"T \mapsto \hat T", pos="above", size="footnotesize", color="accent")
    c.text((3.6, 1.75), "not onto", pos="above", size="footnotesize")
    c.label((3.6, 1.1), r"\mathcal{F}", pos="below", size="footnotesize")
    c.label((3.6, 0), r"\varphi \mapsto \hat \varphi", pos="below", size="footnotesize")
