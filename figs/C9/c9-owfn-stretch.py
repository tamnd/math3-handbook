"""C9, Chapter 2, fig:owfn-stretch. The chain of states and output bits of a generator that adds one bit.

A diagram with no computed data. Each box takes a state of n bits and gives the next state and one output bit.
"""

from mhb.figlib import figure, style, tint

ALT = ("Four boxes marked G in a row. The seed s, also called s0, enters the first box. Each box sends a new state s1, "
       "s2, s3, s4 to the right and one output bit z1, z2, z3, z4 down.")


@figure("c9-owfn-stretch", size=(4.8, 1.15), aspect="auto", alt=ALT)
def chain(c):
    c.view(-2.6, 18.4, -2.7, 1.3)
    for i in range(4):
        x = 4.4 * i
        c.arrow((x - 2.4, 0), (x, 0))
        c.label((x - 1.2, 0), "s_0 = s" if i == 0 else f"s_{i}", pos="above", size="footnotesize")
        c.rounded_rect(x, -1.0, x + 2.0, 1.0, 0.2, fill=tint("accent", 0.85), color="accent")
        c.label((x + 1, 0), "G", pos="center")
        c.arrow((x + 1, -1.0), (x + 1, -2.0))
        c.label((x + 1, -2.0), f"z_{i + 1}", pos="below", size="footnotesize", gap=1)
    c.arrow((15.2, 0), (17.6, 0))
    c.label((16.4, 0), "s_4", pos="above", size="footnotesize")
