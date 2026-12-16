"""G1, Chapter 11, fig:cplt-classes. From a metric to a uniform structure to a topology.

Three rounded boxes in a row: metric spaces, uniform spaces, completely regular spaces. An arrow from each box to
the next says what the passage keeps. Below each box, in muted text, an example: R with |x - y|, the group
{0, 1}^R, and the space [0, omega_1]. The program checks that the boxes do not overlap.
"""

from mhb.figlib import FULL, figure

BOXES = [(0.0, "metric spaces", r"\mathbb{R},\ |x - y|"), (4.0, "uniform spaces", r"\{0, 1\}^{\mathbb{R}}"),
         (8.0, r"completely regular", r"[0, \omega_1]")]
W, H = 3.0, 1.0
assert all(a[0] + W < b[0] for a, b in zip(BOXES, BOXES[1:]))
ALT = ("Three rounded boxes in a row joined by arrows. The first box reads metric spaces, the second uniform "
       "spaces, the third completely regular spaces. The arrows are labelled entourages U_epsilon and "
       "neighbourhoods U[x]. Below the boxes, in grey, the examples R with the distance |x - y|, the group {0, 1} "
       "to the power R, and the ordinal space from 0 to omega_1.")


@figure("g1-cplt-classes", size=(FULL * 0.85, 1.25), aspect="equal", alt=ALT)
def classes(c):
    for x, name, ex in BOXES:
        c.rounded_rect(x, 0, x + W, H, 0.2, color="ink", width=0.8)
        c.text((x + W / 2, H / 2 + (0.15 if "regular" in name else 0)), name, pos="center", size="footnotesize")
        if "regular" in name:
            c.text((x + W / 2, H / 2 - 0.2), "spaces", pos="center", size="footnotesize")
        c.label((x + W / 2, -0.15), ex, pos="below", size="scriptsize", color="muted")
    c.arrow((W + 0.1, H / 2), (4.0 - 0.1, H / 2), color="accent", width=0.8)
    c.label((W + 0.5, H / 2), r"U_\varepsilon", pos="above", size="scriptsize", color="accent")
    c.arrow((7.0 + 0.1, H / 2), (8.0 - 0.1, H / 2), color="accent", width=0.8)
    c.label((7.5, H / 2), r"U[x]", pos="above", size="scriptsize", color="accent")
    c.view(-0.1, 11.1, -0.75, 1.1)
