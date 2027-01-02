"""F11, Chapter 12, fig:hlea-collapse. The identity of C and the constant map k, on the loop.

On the left the type C, drawn as a circle with the point base and the arrow of the loop. Two arrows go to two copies of
C on the right. The upper one, id, keeps the loop. The lower one, k, sends the loop to refl at base, so only the point
is drawn dark there. The program checks that the three circles are equal and that both arrows stay outside of them.
"""

import numpy as np

from mhb.figlib import figure

W, H = 5.0, 2.3
R = 0.36
A, B1, B2 = np.array([0.95, 1.15]), np.array([3.2, 1.72]), np.array([3.2, 0.58])


def ends(p, q, gap=0.14):
    d = (q - p) / np.linalg.norm(q - p)
    return p + (R + gap) * d, q - (R + gap) * d


for q in (B1, B2):
    s, t = ends(A, q)
    for x in np.linspace(0, 1, 50):
        z = s + x * (t - s)
        assert all(np.linalg.norm(z - m) > R + 0.1 for m in (A, B1, B2))
assert np.linalg.norm(B1 - B2) > 2 * R

ALT = ("On the left a circle C with the point base and an arrow for the loop. An arrow id goes up to a circle on the "
       "right with the point base and the value loop. An arrow k goes down to a circle drawn in grey, with the point "
       "base and the value refl.")


@figure("f11-hlea-collapse", size=(W, H), alt=ALT)
def collapse(c):
    c.view(0, W, 0, H)
    for m, col, w in ((A, "accent", 1.2), (B1, "accent", 1.2), (B2, "light", 0.8)):
        c.circle(m, R, color=col, width=w)
        c.point(m - (0, R))
    for m in (A, B1):
        c.path([m + R * np.array([np.cos(t), np.sin(t)]) for t in np.linspace(1.35, 1.75, 9)], color="accent",
               width=1.2, arrow="->")
    c.label(A - (0, R), r"\mathrm{base}", pos="below", size="footnotesize")
    c.label(A + (0, R), r"\mathrm{loop}", pos="above", size="footnotesize", color="accent")
    c.label(A, "C", pos="center", size="footnotesize")
    for q, lab, pos in ((B1, r"\mathrm{id}", "above"), (B2, "k", "below")):
        s, t = ends(A, q)
        c.arrow(s, t, width=0.8)
        c.label((s + t) / 2, lab, pos=pos, size="footnotesize")
    c.label(B1 + (R, 0), r"\mathrm{ap}_{\mathrm{id}}(\mathrm{loop}) = \mathrm{loop}", pos="right", size="scriptsize",
            color="accent")
    c.label(B2 + (R, 0), r"\mathrm{ap}_k(\mathrm{loop}) = \mathrm{ref\mkern1mu l}", pos="right", size="scriptsize")
