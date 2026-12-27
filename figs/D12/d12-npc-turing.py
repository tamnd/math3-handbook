"""D12, Chapter 11, fig:npc-turing. A Turing machine for palindromes: its tape, its head and its table of moves.

The table is the machine Palindromes of examples/D12/np/turing.go, built here by the same loop. The program runs it
on the input 1001, checks that it accepts in (n+1)(n+2)/2 = 15 steps, and draws the configuration after 3 steps: the
first 1 is crossed off, and the head, in the state r1, is moving right. A missing entry in the table rejects.
"""

from mhb.figlib import FULL, figure, style, tint

D = {}


def rule(s, c, t, w, m):
    D[(s, c)] = (t, w, m)


rule("s", "_", "yes", "_", 1)
for ch in "01":
    rule("s", ch, "r" + ch, "_", 1)
    rule("r" + ch, "0", "r" + ch, "0", 1)
    rule("r" + ch, "1", "r" + ch, "1", 1)
    rule("r" + ch, "_", "c" + ch, "_", -1)
    rule("c" + ch, "_", "yes", "_", 1)
    rule("c" + ch, ch, "b", "_", -1)
    rule("b", ch, "b", ch, -1)
rule("b", "_", "s", "_", 1)


def run(word, stop=None):
    tape, state, head, steps = list(word) or ["_"], "s", 0, 0
    while state not in ("yes", "no") and steps != stop:
        if (state, tape[head]) not in D:
            state = "no"
            break
        state, tape[head], m = D[(state, tape[head])]
        head = max(0, head + m)
        if head == len(tape):
            tape.append("_")
        steps += 1
    return state, tape, head, steps


assert run("1001")[0] == "yes" and run("1001")[3] == 15 and run("1011")[0] == "no"
STATE, TAPE, HEAD, _ = run("1001", stop=3)
assert (STATE, "".join(TAPE), HEAD) == ("r1", "_001", 3)
TAPE = TAPE + ["_"] * (7 - len(TAPE))
STATES = ["s", "r0", "r1", "c0", "c1", "b"]
SYMS = ["0", "1", "_"]
SHOW = {"_": r"\sqcup"}


def entry(s, c):
    if (s, c) not in D:
        return "-"
    t, w, m = D[(s, c)]
    return f"{t},{SHOW.get(w, w)},{'R' if m > 0 else 'L'}"


ALT = ("Left: a tape with the cells blank, 0, 0, 1, blank, blank, blank; the first cell held 1 and is crossed off. "
       "The head points to the fourth cell, in the state r1. Right: the table of moves, a row for each state s, r0, "
       "r1, c0, c1, b and a column for each symbol 0, 1, blank. An entry gives the new state, the symbol written and "
       "the move L or R: " + "; ".join(f"{s} on {c}: {entry(s, c)}" for s in STATES for c in SYMS)
       .replace(" on _", " on blank").replace(r"\sqcup", "blank") + ".")


@figure("d12-npc-turing", size=(FULL, 2.0), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def turing(a, b):
    w = 0.5
    for i, sym in enumerate(TAPE):
        a.polygon([(i * w, 0), ((i + 1) * w, 0), ((i + 1) * w, w), (i * w, w)], color="ink", width=style.CTRL,
                  fill=tint("accent", 0.8) if i == HEAD else "white")
        a.label(((i + 0.5) * w, w / 2), SHOW.get(sym, sym), pos="center", size="footnotesize")
    a.segment((0.12, 0.1), (0.38, 0.4), color="muted", width=style.CTRL)
    a.text((len(TAPE) * w + 0.05, w / 2), "...", pos="right", size="footnotesize")
    a.arrow(((HEAD + 0.5) * w, -0.75), ((HEAD + 0.5) * w, -0.05), color="accent", width=style.CTRL)
    a.label(((HEAD + 0.5) * w, -0.75), r"\text{state } " + STATE, pos="below", size="footnotesize", color="accent")
    a.text((0, w + 0.15), "tape after 3 steps on 1001", pos="above right", size="footnotesize")
    cw, rh = 0.95, 0.27
    for j, c in enumerate(SYMS):
        b.label(((j + 1.5) * cw, 0), SHOW.get(c, c), pos="center", size="footnotesize")
    for i, s in enumerate(STATES):
        y = -(i + 1) * rh
        b.label((0.5 * cw, y), s, pos="center", size="footnotesize")
        for j, c in enumerate(SYMS):
            hot = (s, c) == (STATE, TAPE[HEAD])
            b.label(((j + 1.5) * cw, y), entry(s, c), pos="center", size="scriptsize",
                    color="accent" if hot else "ink")
    b.segment((0, -0.5 * rh), (4 * cw, -0.5 * rh), color="muted", width=style.CTRL)
    b.segment((cw, 0.5 * rh), (cw, -(len(STATES) + 0.5) * rh), color="muted", width=style.CTRL)
