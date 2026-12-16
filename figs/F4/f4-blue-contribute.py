"""F4, Chapter 10, fig:blue-contribute. The path of one node of a blueprint from its claim to its merge.

The steps follow Section 10.6. The blue steps are done by the contributor, the grey ones by the maintainers of the
project and by its automatic checks. The path runs to the right along the top row and back along the bottom row. The
dashed arrow is the way back from review, when the reviewers ask for changes.
"""

from mhb.figlib import FULL, figure, style, tint

# (x, y, line 1, line 2, yours)
STEPS = [
    (0.0, 1, "read the", "blueprint", True),
    (2.3, 1, "claim a", "ready node", True),
    (4.6, 1, "fork and", "branch", True),
    (6.9, 1, "replace", r"\texttt{sorry}", True),
    (9.2, 1, r"\texttt{lake build},", r"\texttt{\#print axioms}", True),
    (9.2, 0, "open a", "pull request", True),
    (6.9, 0, "automatic", "checks", False),
    (4.6, 0, "review", "", False),
    (2.3, 0, "merge", "", False),
    (0.0, 0, r"\texttt{\textbackslash leanok}", "in the blueprint", False),
]
W, H = 1.8, 0.5
assert sum(1 for s in STEPS if s[4]) == 6

ALT = ("Ten boxes in two rows. Top row, left to right, in blue: read the blueprint, claim a ready node, fork and "
       "branch, replace sorry, lake build and #print axioms. An arrow goes down to the blue box open a pull "
       "request, and the bottom row goes right to left in grey: automatic checks, review, merge, and leanok in the "
       "blueprint. A dashed arrow goes from review back up to replace sorry, labelled changes.")


@figure("f4-blue-contribute", size=(FULL, 1.4), alt=ALT)
def contribute(c):
    for (x0, y0, *_), (x1, y1, *_) in zip(STEPS, STEPS[1:]):
        if y0 == y1:
            s = 1 if x1 > x0 else -1
            c.arrow((x0 + s * W / 2, y0), (x1 - s * W / 2, y1), color="ink", width=style.CTRL)
        else:
            c.arrow((x0, y0 - H / 2), (x1, y1 + H / 2), color="ink", width=style.CTRL)
    c.arrow((4.6 + 0.3, H / 2), (6.9 - 0.3, 1 - H / 2), color="series1", width=style.CTRL, dash="dashed")
    c.text((5.6, 0.52), "changes", pos="left", size="scriptsize", color="series1")
    for x, y, l1, l2, yours in STEPS:
        col = "series1" if yours else "muted"
        c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.08, color=col, width=style.CTRL,
                       fill=tint(col, 0.8))
        if l2:
            c.text((x, y + 0.1), l1, size="scriptsize")
            c.text((x, y - 0.11), l2, size="scriptsize")
        else:
            c.text((x, y), l1, size="scriptsize")
