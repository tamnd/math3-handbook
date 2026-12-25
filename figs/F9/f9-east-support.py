"""F9, Chapter 8, fig:east-support. A condition of the Easton product: its support is bounded below each inaccessible."""

from mhb.figlib import FULL, figure

# The columns in order: name or None, and the size of p(kappa) as a part of the column (None: outside the support).
BLOCKS = [
    [(r"\aleph_0", 0.45), (r"\aleph_1", 0.3), (r"\aleph_2", None), (None, 0.55), (None, 0.25), (None, None), (None, 0.4),
     (None, None), (None, None), (None, None)],
    [(r"\theta_0", 0.35), (r"\theta_0^+", None), (None, 0.5), (None, 0.3), (None, None), (None, 0.45), (None, None),
     (None, None), (None, None)],
    [(r"\theta_1", 0.4), (r"\theta_1^+", 0.25)],
]
STEP, GAP, W = 0.5, 0.75, 0.32


def last(block):
    return max(i for i, (_, part) in enumerate(block) if part)


assert all(last(b) < len(b) - 2 for b in BLOCKS[:2])           # below theta_0 and theta_1 the support is bounded
assert BLOCKS[1][0][1] and BLOCKS[2][0][1]                     # at theta_0 and at theta_1 the condition speaks

ALT = ("Twenty-one columns side by side, whose heights increase from left to right. They stand for regular cardinals, and "
       "five have the names aleph_0, aleph_1, aleph_2, theta_0 and theta_1. In some columns the lower part is dark. The "
       "first group ends before theta_0: its last three columns are empty. The column theta_0 has a dark part again. The "
       "second group ends before theta_1 with three empty columns, and theta_1 has a dark part again. Braces under the "
       "empty columns have the label empty.")


@figure("f9-east-support", size=(FULL * 0.92, 2.1), alt=ALT)
def support(c):
    x, k = 0.0, 0
    for b, block in enumerate(BLOCKS):
        for i, (name, part) in enumerate(block):
            h = 1.1 + 0.085 * k + 0.35 * b
            c.polygon([(x, 0), (x + W, 0), (x + W, h), (x, h)], color="muted", width=0.5)
            if part:
                c.polygon([(x, 0), (x + W, 0), (x + W, part * h), (x, part * h)], color="accent", width=0.6, fill="accent")
            if name and "+" not in name:
                c.label((x + W / 2, 0), name, pos="below", size="footnotesize", gap=4)
            if b < 2 and i == last(block):
                start = x + STEP
            x, k = x + STEP, k + 1
        if b < 2:
            c.brace((x - STEP + W, -0.08), (start, -0.08), "empty", math=False, size="footnotesize")
            for d in (0.02, 0.17, 0.32):
                c.point((x + d, 0.12), r=0.6, color="muted")
            x += GAP - 0.25
