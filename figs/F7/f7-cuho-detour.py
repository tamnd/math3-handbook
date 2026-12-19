"""F7, Chapter 3, fig:cuho-detour. A detour of the kind ∧ and the normal derivation after one step.

Left, the derivation of p ∧ q → q whose proof term is λx1:p ∧ q.fst ⟨snd x1, fst x1⟩: the rule ∧I forms q ∧ p and
the rule ∧E under it takes q out again. Right, the derivation of the reduct λx1:p ∧ q.snd x1, which Normalize of
examples/F7/cuho reaches in one step; TRACE is what the command cuho -normalize prints. The two rules of the
detour have a heavier bar and their names are in a series colour.
"""

from f7cuho import draw_nd, layout, leaf, parse, rule, show, tex

from mhb.figlib import FULL, figure

GOAL = "p ∧ q → q"
A = parse(GOAL)
assert show(A) == GOAL and show(A[1]) == "p ∧ q"
PQ = tex(show(A[1]))
EL, IN = r"{\wedge}\mathrm{E}", r"{\wedge}\mathrm{I}"
TRACE = ["0  ∧ detour   λx1:p ∧ q.fst ⟨snd x1, fst x1⟩", "1  normal     λx1:p ∧ q.snd x1"]
assert [t.split()[1] for t in TRACE] == ["∧", "normal"]

LEFT = rule(tex(GOAL), r"{\to}\mathrm{I}^{1}", [
    rule("q", EL, [
        rule(r"q \wedge p", IN, [rule("q", EL, [leaf(PQ, 1)]), rule("p", EL, [leaf(PQ, 1)])],
             color="series1", bold=True)], color="series1", bold=True)])
RIGHT = rule(tex(GOAL), r"{\to}\mathrm{I}^{1}", [rule("q", EL, [leaf(PQ, 1)])])
ML, MR = layout(LEFT), layout(RIGHT)
assert (ML["depth"], MR["depth"]) == (5, 3)

H = 2.0
ROW = 0.3
ALT = ("Left: a derivation. Two assumptions p and q with the label 1 give q and p by and elimination; and "
       "introduction gives q and p; and elimination gives q; arrow introduction with the label 1 gives p and q "
       "to q. The and introduction and the and elimination under it are marked as the detour. Below, the proof "
       "term lambda x1 dot fst of the pair (snd x1, fst x1). An arrow marked one step goes to the right: the "
       "assumption p and q with the label 1 gives q by and elimination, and arrow introduction gives p and q "
       "to q, with the proof term lambda x1 dot snd x1.")


@figure("f7-cuho-detour", size=(FULL, H), alt=ALT)
def detour(c):
    c.view(0, FULL, 0, H)
    y0 = 0.45
    x0 = 0.1
    draw_nd(c, ML, x0, y0, ROW)
    c.label((x0 + ML["cx"], 0.12), tex(r"λx_1{:}p ∧ q.\operatorname{fst} ⟨\operatorname{snd} x_1, "
                                       r"\operatorname{fst} x_1⟩"), pos="center", size="footnotesize", color="muted")
    xr = FULL - MR["w"] - 0.45
    xa0, xa1 = x0 + ML["w"] + 0.15, xr - 0.15
    c.arrow((xa0, y0 + 2 * ROW), (xa1, y0 + 2 * ROW), width=0.6)
    c.text(((xa0 + xa1) / 2, y0 + 2 * ROW + 0.13), "one step", pos="center", size="footnotesize", color="muted")
    draw_nd(c, MR, xr, y0 + ROW, ROW)
    c.label((xr + MR["cx"], 0.12), tex(r"λx_1{:}p ∧ q.\operatorname{snd} x_1"), pos="center", size="footnotesize",
            color="muted")
