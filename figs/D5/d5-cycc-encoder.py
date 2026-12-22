"""D5, Chapter 6, fig:cycc-encoder. The register that divides by 1 + x + x^3, and its states for the message 1011.

The bits enter from m_3 down to m_0. The program runs the register and checks the last state against ex:cycc-encode.
"""

from mhb.figlib import FULL, figure

MESSAGE = (1, 0, 1, 1)
ROWS, state = [("", "", (0, 0, 0))], (0, 0, 0)
for i in (3, 2, 1, 0):
    t = MESSAGE[i] ^ state[2]
    state = (t, state[0] ^ t, state[1])
    ROWS.append((rf"m_{i}={MESSAGE[i]}", str(t), state))
assert state == (1, 0, 0)

ALT = ("Left: three boxes s 0, s 1 and s 2 in a row. A plus sign stands between s 0 and s 1, and another one to the right of "
       "s 2, where the message bits enter. The output t of the right plus sign goes back below the row into s 0 and into "
       "the plus sign between s 0 and s 1. Right: a table of the inputs 1, 1, 0, 1, the values of t, 1, 1, 1, 1, "
       "and the states 000, 110, 101, 100, 100.")


@figure("d5-cycc-encoder", size=(FULL * 0.95, 2.6), alt=ALT)
def draw(c):
    w, ym = 0.6, 0.0
    xs = [0.0, 1.7, 2.75]
    for i, x in enumerate(xs):
        c.rounded_rect(x, ym - w / 2, x + w, ym + w / 2, 0.07, color="ink", width=0.8)
        c.label((x + w / 2, ym), f"s_{i}", pos="center", size="footnotesize", gap=0)
    mid, end, rad = 1.15, 3.85, 0.15
    for x in (mid, end):
        c.circle((x, ym), rad, color="ink", width=0.7)
        c.label((x, ym), "+", pos="center", size="footnotesize", gap=0)
    c.arrow((xs[0] + w, ym), (mid - rad, ym), width=0.7)
    c.arrow((mid + rad, ym), (xs[1], ym), width=0.7)
    c.arrow((xs[1] + w, ym), (xs[2], ym), width=0.7)
    c.arrow((xs[2] + w, ym), (end - rad, ym), width=0.7)
    c.arrow((end, ym + 0.85), (end, ym + rad), width=0.7)
    c.label((end, ym + 1.0), "m_i", pos="center", size="footnotesize", gap=0)
    xl, yb = -0.4, -0.8
    c.path([(end, ym - rad), (end, yb), (xl, yb), (xl, ym), (0, ym)], color="accent", width=0.8, arrow="->")
    c.path([(mid, yb), (mid, ym - rad)], color="accent", width=0.8, arrow="->")
    c.point((mid, yb), color="accent", r=1.5)
    c.label((2.5, yb - 0.2), "t", pos="center", size="footnotesize", gap=0, color="accent")
    cols, top, dy = (5.35, 6.25, 7.25), 1.1, 0.4
    for x, h in zip(cols, (r"\text{input}", "t", "s_0 s_1 s_2")):
        c.label((x, top), h, pos="center", size="scriptsize", gap=0, color="muted")
    c.segment((4.8, top - 0.2), (7.8, top - 0.2), color="light", width=0.7)
    for j, (a, b, s) in enumerate(ROWS):
        y = top - 0.42 - j * dy
        if a:
            c.label((cols[0], y), a, pos="center", size="scriptsize", gap=0)
            c.label((cols[1], y), b, pos="center", size="scriptsize", gap=0, color="accent")
        c.label((cols[2], y), rf"\mathtt{{{''.join(map(str, s))}}}", pos="center", size="scriptsize", gap=0)
