"""F5, Chapter 2, fig:turm-automaton. A finite automaton is a Turing machine whose head only moves right.

Left, the automaton with two states e and o that accepts the words over {0, 1} with an even number of 1s. Right, the
run on 1001 of the Turing machine of prop:turm-automaton built from it: in state q on symbol a it writes a back, moves
right and goes to the state the automaton goes to, and it halts on the first blank. The tape never changes and the
head never turns, so the state at the halt is the state the automaton ends in; e means accept. The program builds the
machine from the automaton, checks the run, and checks on all words of length at most 10 that the machine halts in e
exactly when the number of 1s is even.
"""

from itertools import product

from f5kit import spacetime, tm, tm_run, tm_span

from mhb.figlib import FULL, figure, tint

DFA = {("e", "0"): "e", ("e", "1"): "o", ("o", "0"): "o", ("o", "1"): "e"}
M = tm(*[f"{q} {a} {a} R {p}" for (q, a), p in DFA.items()])
for n in range(11):
    for w in product("01", repeat=n):
        conf = tm_run(M, "e", "".join(w))
        assert (conf[-1][0] == "e") == (w.count("1") % 2 == 0) and len(conf) - 1 == n
RUN = tm_run(M, "e", "1001")
assert [q for q, _, _ in RUN] == ["e", "o", "o", "o", "e"]
assert all(t == RUN[0][1] for _, t, _ in RUN)

ALT = ("Left, a diagram with two circles e and o, e marked as the start and as accepting: each state loops on 0, "
       "and 1 leads from e to o and from o to e. Right, five rows of the tape 1001: the head steps one cell to the "
       "right in each row, the tape never changes, and the states are e, o, o, o, e.")


@figure("f5-turm-automaton", size=(FULL, 1.6), alt=ALT)
def automaton(c):
    pos = {"e": (0.6, 0.0), "o": (2.2, 0.0)}
    r = 0.22
    for q, p in pos.items():
        c.circle(p, r, color="accent" if q == "e" else "ink", width=0.6, fill="white")
        if q == "e":
            c.circle(p, r - 0.05, color="accent", width=0.4)
        c.label(p, q, pos="center", size="small")
        c.arc((p[0], p[1] + r + 0.1), 0.14, -40, 220, color="ink", width=0.5)
        c.label((p[0], p[1] + r + 0.3), "0", pos="above", size="scriptsize")
    c.path([(-0.05, 0.0), (0.6 - r, 0.0)], arrow="->", width=0.5)
    c.path([(0.6 + r * 0.8, 0.12), (2.2 - r * 0.8, 0.12)], arrow="->", width=0.5)
    c.path([(2.2 - r * 0.8, -0.12), (0.6 + r * 0.8, -0.12)], arrow="->", width=0.5)
    c.label((1.4, 0.12), "1", pos="above", size="scriptsize")
    c.label((1.4, -0.12), "1", pos="below", size="scriptsize")
    lo, hi = tm_span(RUN)
    c.label((3.6, 0.75), r"\text{the machine on } \mathtt{1001}", pos="right", size="small", color="accent")
    spacetime(c, RUN, 3.7, 0.55, 0.26, 0.2, lo, hi)
