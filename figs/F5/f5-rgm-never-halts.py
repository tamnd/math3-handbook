"""F5, Chapter 1, fig:rgm-never-halts. A run that never halts because it comes back to where it was.

The program PingPong of the text moves the 1 of R1 into R2 and back again. On input 1 its configurations c_0, ...,
c_7 are all different, and c_8 = c_0: from there the run repeats the same eight configurations for ever, so it never
reaches a halting configuration. The program checks the eight configurations against the machine of f5kit and checks
that the first repeat is c_8 = c_0.
"""

import math

from f5kit import PING_PONG, halted, show, trace

from mhb.figlib import FULL, figure, tint

TR = trace(PING_PONG, 1, limit=8)
assert len(TR) == 9 and TR[8] == TR[0] and len(set(TR[:8])) == 8
assert not any(halted(PING_PONG, c) for c in TR)

ALT = ("Left: the six instructions of the program. Right: eight configurations on a ring, c_0 = (1; 0, 1, 0, 0) at "
       "the top, joined by arrows clockwise; the arrow from c_7 goes back to c_0.")


def conf(c):
    l, r = c
    return f"({l};\\ {', '.join(map(str, r))})"


@figure("f5-rgm-never-halts", size=(FULL, 2.45), alt=ALT)
def never_halts(c):
    c.view(-3.2, 2.6, -1.25, 1.25)
    c.text((-2.6, 1.05), "PingPong", pos="right", size="small", color="accent")
    for i, ins in enumerate(PING_PONG):
        c.label((-2.6, 0.75 - 0.27 * i), rf"{i + 1}\quad \mathrm{{{show(ins).split('(')[0]}}}"
                + (f"({show(ins).split('(')[1]}" if "(" in show(ins) else ""), pos="right", size="small")
    R = 1.0
    pos = [(0.55 + 1.45 * R * math.sin(2 * math.pi * k / 8), R * math.cos(2 * math.pi * k / 8)) for k in range(8)]
    for k in range(8):
        p, q = pos[k], pos[(k + 1) % 8]
        f = 0.36 if abs(q[1] - p[1]) < 0.4 else 0.2
        a = (p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1]))
        b = (p[0] + (1 - f) * (q[0] - p[0]), p[1] + (1 - f) * (q[1] - p[1]))
        c.arrow(a, b, width=0.6, color="accent" if k == 7 else "ink")
    for k, p in enumerate(pos):
        c.label(p, conf(TR[k]), pos="center", size="footnotesize", halo=True)
        ang = 2 * math.pi * k / 8
        c.label((0.55 + 1.45 * 1.33 * math.sin(ang), 1.27 * math.cos(ang)), f"c_{k}", pos="center",
                size="scriptsize", color="muted")
