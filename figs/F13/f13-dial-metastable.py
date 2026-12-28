"""F13, Chapter 7, fig:dial-metastable. The sequence 1 - n/10 with the windows from n to 2n + 1 along the walk from 0.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def a(n):
    return max(Fraction(0), 1 - Fraction(n, 10))


WINDOWS = [(0, 1)]
while a(WINDOWS[-1][0]) - a(WINDOWS[-1][1]) >= Fraction(1, 10):
    n = WINDOWS[-1][1]
    WINDOWS.append((n, 2 * n + 1))
assert WINDOWS == [(0, 1), (1, 3), (3, 7), (7, 15), (15, 31)]

HI = 2.2
ALT = ("The points of a sequence over the places 0 to 32. They fall in a straight line from 1 at the place 0 to "
       "0 at the place 10, and then they stay at 0. Below the axis are five horizontal bars one after the other, "
       "for the windows from 0 to 1, 1 to 3, 3 to 7, 7 to 15 and 15 to 31. The first four bars are gray, with "
       "the words: falls by 0.1 or more. The last bar is colored and has the word: calm.")


@figure("f13-dial-metastable", size=(FULL, HI), alt=ALT)
def metastable(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx, y0, dy = 0.75, 0.375, 1.75, 3.1
    c.segment((x0, y0), (x0 + 32.6 * dx, y0), color="muted", width=0.5)
    c.segment((x0, y0), (x0, y0 + dy + 0.25), color="muted", width=0.5)
    for v, s in ((0, "0"), (1, "1")):
        c.label((x0 - 0.12, y0 + v * dy), s, pos="left", size="footnotesize", color="muted", gap=0)
    for n in range(33):
        c.point((x0 + n * dx, y0 + float(a(n)) * dy), color="ink", r=1.3)
    for i, (n, m) in enumerate(WINDOWS):
        good = i == len(WINDOWS) - 1
        col, y = ("accent", 0.75) if good else ("muted", 0.75)
        p, q = x0 + n * dx, x0 + m * dx
        c.segment((p + 0.03, y), (q - 0.03, y), color=col, width=2.4 if good else 1.6)
        for x in (p, q):
            c.segment((x, y - 0.12), (x, y + 0.12), color=col, width=0.8)
        c.segment((q, y0), (q, y0 + float(a(m)) * dy), color="light", width=0.5)
        c.label((q, y0 - 0.32), str(m), pos="center", size="footnotesize", color="muted")
    c.label((x0, y0 - 0.32), "0", pos="center", size="footnotesize", color="muted")
    c.text((x0 + 7.5 * dx, 0.32), "falls by 0.1 or more", size="footnotesize", color="muted")
    c.text((x0 + 23 * dx, 0.32), "calm", size="footnotesize", color="accent")
