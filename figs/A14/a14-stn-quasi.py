"""A14, Chapter 3, fig:stn-quasi. The main step of prop:stn-boolean-space: the quasi-component Q of x split into
closed parts A (with x) and B, disjoint open sets U and V around them, and a clopen set W about x, drawn in two
parts, inside U and V. Checked by eye: A lies in the left part of W inside U, B in the right part inside V, and U and
V do not meet."""

from mhb.figlib import figure, tint

ALT = ("A rounded box labelled X. On the left a dashed circle U, on the right a dashed circle V, not meeting. "
       "Inside each circle a shaded rounded square, the two parts of a clopen set W. Inside the left square a small "
       "disc A with the point x, inside the right square a small disc B.")


@figure("a14-stn-quasi", size=(3.4, 1.8), alt=ALT)
def quasi(c):
    c.rounded_rect(0, 0, 5.2, 2.6, 0.2, color="ink", width=0.6)
    c.label((2.6, 2.6), "X", pos="above", size="scriptsize")
    for cx, part, name in ((1.4, "A", "U"), (3.8, "B", "V")):
        c.circle((cx, 1.3), 0.95, color="ink", width=0.5, dash="dashed")
        c.rounded_rect(cx - 0.55, 0.75, cx + 0.55, 1.85, 0.12, color="accent", width=0.5, fill=tint("accent", 0.85))
        c.circle((cx, 1.3), 0.24, color="ink", width=0.5, fill=tint("ink", 0.7))
        c.label((cx + 0.32, 1.3), part, pos="right", size="scriptsize")
        c.label((cx - 0.7, 2.15), name, pos="center", size="scriptsize")
    c.point((1.4, 1.3), "x", pos="below", size="scriptsize")
    c.label((2.6, 0.45), "W", pos="center", size="scriptsize", color="accent")
