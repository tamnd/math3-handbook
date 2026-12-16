"""G1, Chapter 11, fig:cplt-polish-image. A continuous map from N onto a Polish space, built from closed sets.

Left: the cylinders N_(0), N_(1), N_(2) of N as boxes in a row, with the cylinders N_(1,0), N_(1,1), N_(1,2) as
smaller boxes below N_(1). Right: a blob for the Polish space X, covered by three overlapping closed discs F_(0),
F_(1), F_(2), with three small closed discs F_(1,0), F_(1,1), F_(1,2) inside F_(1). Arrows join N_(1) to F_(1) and
N_(1,2) to F_(1,2). The program checks that the small discs lie inside F_(1) and that the large discs overlap.
"""

import math

from mhb.figlib import FULL, figure

BIG = {0: ((5.6, 1.6), 0.95), 1: ((6.9, 1.2), 1.0), 2: ((6.4, 2.4), 0.9)}
SMALL = {0: ((6.55, 1.0), 0.38), 1: ((7.3, 0.85), 0.38), 2: ((7.05, 1.65), 0.36)}
for (p, r) in SMALL.values():
    q, R = BIG[1]
    assert math.dist(p, q) + r <= R + 1e-9
for i in range(3):
    for j in range(i + 1, 3):
        assert math.dist(BIG[i][0], BIG[j][0]) < BIG[i][1] + BIG[j][1]
BOX_W, BOX_H = 1.0, 0.5
TOPS = {0: (0.0, 2.6), 1: (1.3, 2.6), 2: (2.6, 2.6)}
SUBS = {0: (0.75, 1.4), 1: (1.3, 1.4), 2: (1.85, 1.4)}
ALT = ("Left: three boxes in a row labelled N_(0), N_(1), N_(2), followed by dots, and below N_(1) three smaller "
       "boxes labelled (1,0), (1,1), (1,2). Right: a rounded region X covered by three overlapping discs labelled "
       "F_(0), F_(1), F_(2); inside F_(1) lie three small discs. An arrow goes from the box N_(1) to the disc F_(1), "
       "and another from the small box (1,2) to one small disc inside F_(1).")


def box(c, p, w, h, color, label):
    x, y = p
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color=color, width=0.8, closed=True)
    c.label((x + w / 2, y + h / 2), label, pos="center", size="scriptsize", color=color)


def circ(c0, r):
    return [(c0[0] + r * math.cos(2 * math.pi * k / 60), c0[1] + r * math.sin(2 * math.pi * k / 60)) for k in range(60)]


@figure("g1-cplt-polish-image", size=(FULL * 0.95, 2.1), aspect="equal", alt=ALT)
def polish_image(c):
    for i, p in TOPS.items():
        box(c, p, BOX_W, BOX_H, "accent" if i == 1 else "ink", f"N_{{({i})}}")
    c.text((3.85, 2.85), "...", pos="center", size="footnotesize")
    c.segment((1.3, 2.6), (0.75, 1.9), color="muted", width=0.5, dash="dashed")
    c.segment((2.3, 2.6), (2.3, 1.9), color="muted", width=0.5, dash="dashed")
    for j, p in SUBS.items():
        box(c, p, 0.5, 0.5, "accent" if j == 2 else "ink", f"1{j}")
    c.label((1.55, 1.4), r"N_{(1,j)}", pos="below", size="scriptsize")
    c.rounded_rect(4.4, -0.05, 8.2, 3.5, 0.5, color="muted", width=0.6)
    c.label((4.55, 3.3), "X", pos="right", size="footnotesize")
    for i, (p, r) in BIG.items():
        c.region(circ(p, r), color="accent" if i == 1 else "muted", k=0.88 if i == 1 else 0.93)
    for i, (p, r) in BIG.items():
        c.circle(p, r, color="accent" if i == 1 else "ink", width=0.7)
    for i, pos, lab in [(0, (5.1, 2.0), "F_{(0)}"), (2, (6.4, 2.85), "F_{(2)}"), (1, (7.95, 0.45), "F_{(1)}")]:
        c.label(pos, lab, pos="center", size="scriptsize", color="accent" if i == 1 else "ink")
    for j, (p, r) in SMALL.items():
        c.circle(p, r, color="accent" if j == 2 else "ink", width=0.9 if j == 2 else 0.5)
    c.arrow((2.35, 2.85), (5.95, 1.25), color="accent", width=0.7)
    c.arrow((2.35, 1.65), (6.72, 1.6), color="accent", width=0.7)
    c.view(-0.2, 8.4, -0.2, 3.6)
