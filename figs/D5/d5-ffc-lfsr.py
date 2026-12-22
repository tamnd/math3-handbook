"""D5, Chapter 5, fig:ffc-lfsr. The register of x^4 + x + 1 and the cycle of its 15 nonzero states.

A step sends (s0, s1, s2, s3) to (s3, s0 + s3, s1, s2), the multiplication by x modulo x^4 + x + 1. The program follows the
states from 1000 and checks that the cycle has length 15 and so meets every nonzero state.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure


def step(s):
    return s[3], (s[0] + s[3]) % 2, s[1], s[2]


STATES = [(1, 0, 0, 0)]
while step(STATES[-1]) != STATES[0]:
    STATES.append(step(STATES[-1]))
assert len(set(STATES)) == 15 and (0, 0, 0, 0) not in STATES
assert STATES[4] == (1, 1, 0, 0)

ALT = ("Left: four boxes s 0 to s 3 in a row, each with an arrow to the next. The value of s 3 goes back below the row "
       "into s 0, and a branch goes to a plus sign between s 0 and s 1. Right: 15 states of four bits on a circle, joined "
       "by arrows clockwise from 1000 at the top. The next states are 0100, 0010, 0001 and 1100, and the last one "
       "is 1001.")


@figure("d5-ffc-lfsr", size=(FULL, 2.7), alt=ALT)
def lfsr(c):
    w, h, y = 0.62, 0.62, 0.0
    xs = [0.0, 1.75, 2.85, 3.95]
    for i, x in enumerate(xs):
        c.rounded_rect(x, y, x + w, y + h, 0.07, color="ink", width=0.8)
        c.label((x + w / 2, y + h / 2), f"s_{i}", pos="center", size="footnotesize", gap=0)
    ym, add = y + h / 2, 1.18
    c.circle((add, ym), 0.15, color="ink", width=0.7)
    c.label((add, ym), "+", pos="center", size="footnotesize", gap=0)
    c.arrow((xs[0] + w, ym), (add - 0.15, ym), width=0.7)
    c.arrow((add + 0.15, ym), (xs[1], ym), width=0.7)
    for i in (1, 2):
        c.arrow((xs[i] + w, ym), (xs[i + 1], ym), width=0.7)
    xr, xl, yb = xs[3] + w + 0.3, -0.35, -0.5
    c.path([(xs[3] + w, ym), (xr, ym), (xr, yb), (xl, yb), (xl, ym), (0, ym)], color="accent", width=0.8, arrow="->")
    c.path([(add, yb), (add, ym - 0.15)], color="accent", width=0.8, arrow="->")
    c.point((add, yb), color="accent", r=1.5)
    cx, cy, r = 8.1, 0.05, 1.75

    def at(k, q=r):
        t = pi / 2 - 2 * pi * k / 15
        return cx + q * cos(t), cy + q * sin(t)

    for k, s in enumerate(STATES):
        c.arrow(at(k + 0.13), at(k + 0.87), color="muted", width=0.7)
        c.point(at(k), color="accent" if k == 0 else "ink", r=2.2)
        c.label(at(k, r + 0.38), rf"\mathtt{{{''.join(map(str, s))}}}", pos="center", size="scriptsize", gap=0,
                color="accent" if k == 0 else "ink")
    c.text((cx, cy), "15 steps", pos="center", size="footnotesize")
