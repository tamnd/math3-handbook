"""F9, Chapter 2, fig:cstr-def-step. One step from A = V_3 to Def(A), with a formula and a parameter."""

from mhb.figlib import FULL, figure, tint

A = range(4)                                       # V_3 by codes
PARAMETER = 3                                      # the element 2 = {0, 1}
PICKED = [x for x in A if PARAMETER >> x & 1]
assert PICKED == [0, 1]
CODE = sum(1 << x for x in PICKED)
SUBSETS = range(16)                                # A is finite, so Def(A) has all subsets
assert CODE in SUBSETS and CODE == PARAMETER       # A is transitive: the parameter is the set that we get
POS = {0: (0.75, 0.6), 1: (1.85, 0.6), 2: (0.75, 2.0), 3: (1.85, 2.0)}
NAMES = ["0", "1", r"\{1\}", "2"]

ALT = ("Left, a frame A with four dots 0, 1, {1} and 2. A loop goes round 0 and 1, and the dot 2 is ringed as the "
       "parameter y. An arrow with the formula x in y leads to the right, to a frame Def(A) with 16 dots in four rows. "
       "One of these dots is ringed and has the label {0, 1}.")


@figure("f9-cstr-def-step", size=(FULL * 0.95, 1.9), alt=ALT)
def def_step(c):
    c.rounded_rect(0, 0, 2.7, 2.7, 0.2, color="ink", width=0.8)
    c.label((1.35, 2.7), "A = V_3", pos="above", size="footnotesize", gap=4)
    c.rounded_rect(0.35, 0.2, 2.35, 1.05, 0.3, color="accent", width=1.0, fill=tint("accent", 0.92))
    for k in A:
        c.point(POS[k], r=2.2, color="accent" if k in PICKED else "ink")
        c.label(POS[k], NAMES[k], pos="right", size="footnotesize", gap=8 if k == PARAMETER else 4)
    c.circle(POS[PARAMETER], 0.16, color="accent", width=0.9)
    c.label((POS[PARAMETER][0], POS[PARAMETER][1] + 0.12), "y", pos="above", size="footnotesize", color="accent", gap=3)
    c.arrow((2.95, 1.35), (6.35, 1.35), color="accent", width=0.9)
    c.label((4.65, 1.35), r"x \in y,\ \text{with } y = 2", pos="above", size="footnotesize", gap=4)
    c.label((4.65, 1.35), r"\{x \in A : x \in 2\}", pos="below", size="footnotesize", gap=4)
    c.rounded_rect(6.6, 0, 9.9, 2.7, 0.2, color="ink", width=0.8)
    c.label((8.25, 2.7), r"\operatorname{Def}(A)", pos="above", size="footnotesize", gap=4)
    for s in SUBSETS:
        x, y = 7.05 + 0.6 * (s % 4), 2.25 - 0.6 * (s // 4)
        c.point((x, y), r=2.0, color="accent" if s == CODE else "ink")
        if s == CODE:
            c.circle((x, y), 0.16, color="accent", width=0.9)
            c.label((x, y), r"\{0, 1\}", pos="right", size="footnotesize", color="accent", gap=8)
