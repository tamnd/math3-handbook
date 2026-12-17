"""A5, Chapter 5, fig:ffld-lfsr. A shift register of four cells over F_2 with feedback x^4 + x + 1.

The state (s_0, s_1, s_2, s_3) stands for s_0 + s_1 x + s_2 x^2 + s_3 x^3 in F_2[x]/(x^4 + x + 1). One step
multiplies by x: since x^4 = x + 1, the new state is (s_3, s_0 + s_3, s_1, s_2). Each cell passes its bit up one
place, and the bit leaving the top cell s_3 feeds back into cell 0 and, through an adder, into cell 1. Top: the
register. Bottom: the 15 states from 1000 (the element 1) to 1001 (x^14); the next step returns to 1000, so the
period is 15, the order of x, and every nonzero state appears once. The program runs the register and checks this.
"""

from mhb.figlib import figure, tint


def step(s):
    s0, s1, s2, s3 = s
    return (s3, (s0 + s3) % 2, s1, s2)


STATES = [(1, 0, 0, 0)]
while True:
    t = step(STATES[-1])
    if t == STATES[0]:
        break
    STATES.append(t)
assert len(STATES) == 15
assert sorted(STATES) == sorted((a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)
                                if (a, b, c, d) != (0, 0, 0, 0))
assert STATES[4] == (1, 1, 0, 0) and STATES[14] == (1, 0, 0, 1)  # x^4 = 1 + x, x^14 = 1 + x^3

ALT = ("Top: four boxes in a row labelled s 0, s 1, s 2, s 3, with arrows from each box to the next. An arrow leaves s 3, "
       "runs below the row, and enters s 0; a branch of it goes to a circled plus sign between s 0 and s 1, which adds "
       "it to the bit of s 0 on its way to s 1. Bottom: a table of 15 columns, the states after 0 to 14 steps from "
       "1000, with the cells holding 1 shaded. Every nonzero pattern of four bits appears once, and the next state "
       "is 1000 again.")


@figure("a5-ffld-lfsr", size=(5.3, 2.9), alt=ALT)
def lfsr(c):
    # the register: cells at x = 0, 2, 4, 6, width 1.2, height 0.8, at y = 3.2
    y0, h, w = 3.6, 0.8, 1.2
    xs = [2.0 + 2.4 * i for i in range(4)]
    for i, x in enumerate(xs):
        c.rounded_rect(x - w / 2, y0, x + w / 2, y0 + h, 0.08, color="ink", width=0.8, fill="white")
        c.label((x, y0 + h / 2), f"s_{i}", pos="center")
    ym = y0 + h / 2
    add = (xs[0] + xs[1]) / 2
    c.circle((add, ym), 0.22, color="ink", width=0.6)
    c.label((add, ym), "+", pos="center", size="footnotesize")
    c.arrow((xs[0] + w / 2, ym), (add - 0.22, ym), width=0.6)
    c.arrow((add + 0.22, ym), (xs[1] - w / 2, ym), width=0.6)
    for i in (1, 2):
        c.arrow((xs[i] + w / 2, ym), (xs[i + 1] - w / 2, ym), width=0.6)
    # feedback from s_3 out to the right, down, back left under the row, into s_0 and the adder
    xr, yb = xs[3] + w / 2 + 0.5, y0 - 0.45
    xl = xs[0] - w / 2 - 0.5
    c.path([(xs[3] + w / 2, ym), (xr, ym), (xr, yb), (xl, yb), (xl, ym), (xs[0] - w / 2, ym)], color="accent",
           width=0.8, arrow="->")
    c.path([(add, yb), (add, ym - 0.22)], color="accent", width=0.8, arrow="->")
    c.point((add, yb), color="accent", r=1.4)
    # the table of states
    cw, ch = 0.82, 0.42
    x0, top = 0.3, 2.55
    for k, s in enumerate(STATES):
        x = x0 + k * cw
        c.label((x + cw / 2, top + 0.05), str(k), pos="above", size="scriptsize", color="muted")
        for r, bit in enumerate(s):
            y = top - (r + 1) * ch
            c.polygon([(x, y), (x + cw, y), (x + cw, y + ch), (x, y + ch)],
                      fill=tint("accent", 0.55) if bit else "white", color="muted", width=0.4)
            c.label((x + cw / 2, y + ch / 2), str(bit), pos="center", size="scriptsize")
    for r in range(4):
        c.label((x0, top - (r + 0.5) * ch), f"s_{r}", pos="left", size="scriptsize")
    c.label((x0 - 0.1, top + 0.05), "k", pos="above left", size="scriptsize", color="muted")
    c.view(-0.6, 12.95, 0.7, 4.55)
