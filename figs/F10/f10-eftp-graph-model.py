"""F10, Chapter 11, fig:eftp-graph-model. One application in the graph model.

The element a = {13, 85} holds two rules, 13 = cp(1, 3) and 85 = cp(5, 7). The rule cp(n, m) gives the output m when
the finite set e_n lies inside the input. Here e_1 = {0} and e_5 = {0, 2}. The program decodes the rules, applies a to
the inputs {0, 2} and {0}, and checks the outputs {3, 7} and {3}.
"""

from mhb.figlib import FULL, figure, tint

from _eftp import apply, cp, finite, unpair

A = frozenset({13, 85})
RULES = [unpair(c) for c in sorted(A)]
assert RULES == [(1, 3), (5, 7)] and [cp(*r) for r in RULES] == [13, 85]
assert finite(1) == {0} and finite(5) == {0, 2}
INPUTS = [frozenset({0, 2}), frozenset({0})]
OUTPUTS = [apply(A, b) for b in INPUTS]
assert OUTPUTS == [frozenset({3, 7}), frozenset({3})]

ALT = ("Left: a box with the element a = {13, 85} and its two rules: 13 = cp(1, 3) says that if e_1 = {0} lies in "
       "the input then 3 is in the output; 85 = cp(5, 7) says that if e_5 = {0, 2} lies in the input then 7 is in "
       "the output. Right: two lines. The input {0, 2} gives the output {3, 7}, since both rules fire. The input {0} "
       "gives the output {3}, since only the first rule fires.")


def setx(s):
    return "\\{" + ", ".join(str(x) for x in sorted(s)) + "\\}"


@figure("f10-eftp-graph-model", size=(FULL * 0.9, 1.6), aspect="auto", alt=ALT)
def graph_model(c):
    c.view(0.0, 11.0, 0.0, 3.6)
    c.path([(0.1, 0.2), (5.2, 0.2), (5.2, 3.4), (0.1, 3.4)], closed=True, color="muted", width=0.5,
           fill=tint("accent", 0.92))
    c.label((2.65, 2.95), "a = \\{13, 85\\}", pos="center", size="footnotesize")
    for i, (n, m) in enumerate(RULES):
        y = 2.0 - i * 1.1
        c.label((2.65, y), f"{cp(n, m)} = \\operatorname{{cp}}({n}, {m}) : \\ e_{n} = {setx(finite(n))} "
                f"\\subseteq b \\Rightarrow {m}", pos="center", size="scriptsize")
    for i, (b, out) in enumerate(zip(INPUTS, OUTPUTS)):
        y = 2.5 - i * 1.4
        c.label((6.6, y), "b = " + setx(b), pos="center", size="footnotesize")
        c.arrow((7.7, y), (8.7, y), color="muted", width=0.5)
        c.label((9.9, y), "a \\cdot b = " + setx(out), pos="center", size="footnotesize")
