"""G27, Chapter 1, fig:pean-cantor-map. The binary map c on the first three levels.

Top: the sets C_1, C_2, C_3 of the middle thirds construction, with the ternary word of each interval of C_3. Bottom:
the interval I cut into the eight dyadic intervals of length 1/8, with their binary words. Thin lines join the ends of
each interval of C_3 to the ends of its dyadic interval. The program checks with exact fractions that c maps the two
ends of each interval of C_3 (the word followed by 000... and by 222...) to the two ends of the dyadic interval with the
same word, and that the right end of each interval and the left end of the next one, the two ends of a gap, go to the
same point.
"""

import itertools
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

WORDS = list(itertools.product((0, 2), repeat=3))


def tern(word, tail):
    """The point 0.word tail tail ... in base 3, tail = 0 or 2."""
    x = sum(Fr(d, 3 ** (k + 1)) for k, d in enumerate(word))
    return x + Fr(tail, 2) * Fr(1, 3 ** len(word))


def c_of(word, tail):
    """c(0.word tail tail ...) = 0.(word/2)(tail/2)... in base 2."""
    x = sum(Fr(d // 2, 2 ** (k + 1)) for k, d in enumerate(word))
    return x + Fr(tail // 2, 2 ** len(word))


ENDS = [(tern(w, 0), tern(w, 2)) for w in WORDS]
IMG = [(c_of(w, 0), c_of(w, 2)) for w in WORDS]
for m, w in enumerate(WORDS):
    assert ENDS[m][1] - ENDS[m][0] == Fr(1, 27)
    assert IMG[m] == (Fr(m, 8), Fr(m + 1, 8))
for m in range(7):
    assert ENDS[m][1] < ENDS[m + 1][0] and IMG[m][1] == IMG[m + 1][0]

ALT = ("Three rows of a Cantor set construction at the top: two, four and eight short intervals, the last ones marked "
       "with words such as 0 0 2. At the bottom the unit interval cut into eight equal parts, marked with words such as "
       "0 0 1. Thin lines join each short interval to the part with the same word, so the two ends of each gap meet at "
       "one point below.")

Y = {1: 0.47, 2: 0.41, 3: 0.30}
YB = 0.0


def level(n):
    out = []
    for w in itertools.product((0, 2), repeat=n):
        a = tern(w, 0)
        out.append((float(a), float(a + Fr(1, 3 ** n))))
    return out


@figure("g27-pean-cantor-map", size=(FULL * 0.9, 1.7), alt=ALT)
def plot(c):
    for n in (1, 2):
        for a, b in level(n):
            c.segment((a, Y[n]), (b, Y[n]), color="muted", width=1.6)
        c.label((-0.02, Y[n]), f"C_{n}", pos="left", size="footnotesize")
    c.label((-0.02, Y[3]), "C_3", pos="left", size="footnotesize")
    c.label((-0.02, YB), "I", pos="left", size="footnotesize")
    for m, w in enumerate(WORDS):
        a, b = (float(t) for t in ENDS[m])
        p, q = (float(t) for t in IMG[m])
        c.segment((p, YB + 0.012), (a, Y[3] - 0.012), color="muted", width=0.35)
        c.segment((q, YB + 0.012), (b, Y[3] - 0.012), color="muted", width=0.35)
        c.segment((a, Y[3]), (b, Y[3]), color="accent", width=2.0)
        c.label(((a + b) / 2, Y[3] + 0.01), "".join(map(str, w)), pos="above", size="scriptsize")
        c.label(((p + q) / 2, YB - 0.012), "".join(str(d // 2) for d in w), pos="below", size="scriptsize")
    c.segment((0, YB), (1, YB), color="ink", width=0.8)
    for m in range(9):
        c.tick((m / 8, YB - 0.008), length=4.0)
    c.view(-0.08, 1.02, -0.07, 0.49)
