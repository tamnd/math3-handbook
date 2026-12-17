"""F5, Chapter 2, fig:turm-trace. The configurations u q v of a run, one a line.

The machine Add of the text adds two numbers in unary. On the input 11_1, that is 2 and 1, it fills the gap, walks
to the end, erases the last 1 and walks back: 10 = 2(2 + 1) + 4 steps, and the tape holds 111. Each line is the configuration after
t steps, written u q v: the tape left of the head, the state, and the tape from the head on, so that the head is on
the first symbol of v. The program runs the machine of f5kit and checks the lines against the run.
"""

from f5kit import tm, tm_output, tm_run, tm_uqv

from mhb.figlib import FULL, figure

ADD = tm("q0 1 1 R q0", "q0 _ 1 R q1", "q1 1 1 R q1", "q1 _ _ L q2", "q2 1 _ L q3", "q3 1 1 L q3", "q3 _ _ R h")
RUN = tm_run(ADD, "q0", "11_1")
LINES = [tm_uqv(c) for c in RUN]
assert len(RUN) - 1 == 10 == 2 * (2 + 1) + 4 and tm_output(RUN[-1]) == ("111", True)
assert LINES[0] == "q0 11_1" and LINES[-1] == "h 111"

ALT = ("Left, the seven transitions of the machine Add. Right, eleven lines numbered 0 to 10, each a configuration: "
       + "; ".join(LINES) + ".")


def tex(line):
    parts = line.split(" ")
    out = []
    for p in parts:
        if p in {"q0", "q1", "q2", "q3", "h"}:
            out.append(r"\;\mathbf{" + (p[0] + "_" + p[1] if len(p) == 2 else p) + r"}\;")
        else:
            out.append(r"\mathtt{" + p.replace("_", r"\sqcup") + "}")
    return "".join(out)


@figure("f5-turm-trace", size=(FULL, 2.2), alt=ALT)
def trace(c):
    c.text((0.0, 0.25), "the machine Add", pos="right", color="accent", size="small")
    for i, row in enumerate(sorted(ADD.items())):
        (q, a), (b, d, p) = row
        s = lambda x: r"\sqcup" if x == "_" else x
        c.label((0.05, -0.05 - 0.24 * i),
                rf"{q[0]}_{q[1]},\ \mathtt{{{s(a)}}} \mapsto \mathtt{{{s(b)}}},\ {'L' if d < 0 else 'R'},\ "
                + (p if p == "h" else rf"{p[0]}_{p[1]}"), pos="right", size="small")
    c.label((2.6, 0.25), r"\text{the run on } \mathtt{11}\sqcup\mathtt{1}", pos="right", color="accent", size="small")
    for t, line in enumerate(LINES):
        y = -0.05 - 0.19 * t
        c.label((2.75, y), str(t), pos="left", size="scriptsize", color="muted")
        c.label((2.85, y), tex(line), pos="right", size="small")
