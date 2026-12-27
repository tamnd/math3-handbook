"""D14, Chapter 8, fig:bqpc-measure. A state of two qubits and the two states after a measurement of the first qubit.

The program computes the probabilities and the states after the measurement.
"""

from math import isclose, sqrt

from mhb.figlib import FULL, figure, tint

WORDS = ["00", "01", "10", "11"]
STATE = [v / sqrt(10) for v in (2, 1, -1, 2)]
PROB = [sum(v * v for w, v in zip(WORDS, STATE) if w[0] == u) for u in "01"]
AFTER = [[v / sqrt(p) if w[0] == u else 0 for w, v in zip(WORDS, STATE)] for u, p in zip("01", PROB)]
assert all(isclose(p, 0.5) for p in PROB)
assert all(isclose(x, y / sqrt(5)) for s, t in zip(AFTER, ([2, 1, 0, 0], [0, 0, -1, 2])) for x, y in zip(s, t))

ALT = ("Three bar charts over the words 00, 01, 10 and 11. The first chart shows the state before the measurement. Its bars have the heights "
       "2, 1, minus 1 and 2 over the root of 10. The first two bars are coloured, and the last two are grey. The second chart is the state after the result 0, "
       "with probability 1/2: the coloured bars are longer, 2 and 1 over the root of 5, and there are no grey bars. The third chart is the state after the "
       "result 1, with probability 1/2: the grey bars are longer, minus 1 and 2 over the root of 5, and there are no coloured bars. The words stand in grey below each chart.")

UNIT = 1.75


@figure("d14-bqpc-measure", size=(FULL, 2.1), alt=ALT)
def draw(c):
    charts = [(0.0, STATE, ["2", "1", "-1", "2"], "10", r"\text{before}"),
              (4.7, AFTER[0], ["2", "1", "", ""], "5", r"\text{result } 0,\ p = \tfrac12"),
              (9.4, AFTER[1], ["", "", "-1", "2"], "5", r"\text{result } 1,\ p = \tfrac12")]
    for x0, state, tops, root, title in charts:
        c.segment((x0 - 0.15, 0), (x0 + 3.45, 0), width=0.5)
        for i, (w, v) in enumerate(zip(WORDS, state)):
            x = x0 + 0.42 + 0.82 * i
            c.label((x, -1.72), w, pos="center", size="footnotesize", color="muted")
            if v == 0:
                continue
            first = w[0] == "0"
            c.polygon([(x - 0.24, 0), (x + 0.24, 0), (x + 0.24, UNIT * v), (x - 0.24, UNIT * v)], color=None,
                      fill="accent" if first else tint("ink", 0.55))
            t = tops[i].lstrip("-")
            c.label((x, UNIT * v), ("-" if v < 0 else "") + rf"\frac{{{t}}}{{\sqrt{{{root}}}}}", pos="above" if v > 0 else "below",
                    size="scriptsize", gap=2)
        c.label((x0 + 1.65, 2.45), title, pos="center", size="small")
    c.view(-0.3, 13.1, -1.95, 2.75)
