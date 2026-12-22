"""D5, Chapter 6, fig:cycc-opening. A codeword of the [7,4] code on a circle of 7 positions and its shift.

The program checks with the powers of alpha, alpha^3 = alpha + 1, that both words are codewords.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

W = (1, 1, 0, 1, 0, 0, 0)
S = W[-1:] + W[:-1]
POWERS = [1, 2, 4, 3, 6, 7, 5]


def syndrome(w):
    s = 0
    for bit, a in zip(w, POWERS):
        s ^= a * bit
    return s


assert S == (0, 1, 1, 0, 1, 0, 0) and syndrome(W) == syndrome(S) == 0

ALT = ("Two circles with 7 points each, at the positions 0 to 6 clockwise from the top. On the left the points 0, 1 and 3 "
       "are filled. An arrow leads to the right circle, where the points 1, 2 and 4 are filled.")


@figure("d5-cycc-opening", size=(FULL * 0.8, 2.35), alt=ALT)
def draw(c):
    for w, cx in ((W, 0.0), (S, 3.7)):
        def at(i, r=1.0):
            t = pi / 2 - 2 * pi * i / 7
            return cx + r * cos(t), r * sin(t)

        c.circle((cx, 0), 1, color="light", width=0.7)
        for i, bit in enumerate(w):
            c.point(at(i), color="accent" if bit else "ink", r=3.4, hollow=not bit)
            c.label(at(i, 1.24), str(i), pos="center", size="scriptsize", gap=0, color="muted")
        c.label((cx, 0), rf"\mathtt{{{''.join(map(str, w))}}}", pos="center", size="footnotesize", gap=0)
    c.arrow((1.5, 0), (2.2, 0), width=0.9)
    c.text((1.85, 0.08), "one step", pos="above", size="scriptsize")
