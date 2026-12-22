"""A10, Chapter 3, fig:resl-no-projective. The open sets in the proof that Sh(R, Ab) has too few projectives.

V is an interval around 0 without w, U is the line without 0, and W is an interval with 0 and w. The program checks the
three facts that the proof uses: V and U cover the line, 0 is in W and not in U, and w is in W and not in V.
"""

from mhb.figlib import FULL, figure

V, W, w = (-0.8, 0.8), (-1.9, 1.9), 1.35
in_V = lambda t: V[0] < t < V[1]
in_W = lambda t: W[0] < t < W[1]
in_U = lambda t: t != 0
assert all(in_V(k / 100) or in_U(k / 100) for k in range(-300, 301))
assert in_W(0) and not in_U(0) and in_W(w) and not in_V(w) and in_V(0)

ALT = ("A line with the points 0 and w. Above it, on three levels, are open sets of the line. The interval V is colored, "
       "contains 0 and ends before w. The interval W contains both 0 and w. The set of all points other than 0 consists "
       "of two half lines with a hollow dot at 0.")

L = 3.0


@figure("a10-resl-no-projective", size=(FULL, 2.0), alt=ALT)
def no_projective(c):
    for t in (0.0, w):
        c.segment((t, 0.0), (t, 1.75), color="muted", width=0.5, dash="dashed")
    c.arrow((-L - 0.3, 0), (L + 0.3, 0), width=0.6)
    c.label((L + 0.65, 0), r"\mathbb{R}", pos="center")
    c.point((0, 0), "0", pos="below", r=2.0)
    c.point((w, 0), "w", pos="below", r=2.0)
    for y, (a, b), col, name in ((0.5, V, "accent", "V"), (1.0, W, "ink", "W")):
        c.segment((a, y), (b, y), color=col, width=1.6)
        for e in (a, b):
            c.point((e, y), hollow=True, r=2.2, color=col)
        c.label((L + 0.65, y), name, pos="center", color=col)
    c.arrow((0, 1.5), (-L - 0.3, 1.5), color="ink", width=1.6)
    c.arrow((0, 1.5), (L + 0.3, 1.5), color="ink", width=1.6)
    c.point((0, 1.5), hollow=True, r=2.2)
    c.label((L + 0.72, 1.5), r"\mathbb{R} \setminus \{0\}", pos="right", gap=0)
