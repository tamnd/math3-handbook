"""F3, Chapter 9, fig:club-club. A club in omega_1 and a set that is not closed.

Top row: a club C, drawn as three increasing sequences of points whose suprema alpha_1, alpha_2, alpha_3 lie in C.
Bottom row: successor ordinals, hollow, whose limits omega, omega 2, omega 3 are missing.
"""

from mhb.figlib import FULL, figure

LIMS = [3.0, 6.0, 8.5]
STARTS = [0.4, 3.4, 6.4]
K = 9


def seq(a, b):
    return [b - (b - a) * 0.62 ** k for k in range(K)]


SEQS = [seq(a, b) for a, b in zip(STARTS, LIMS)]
assert all(s[i] < s[i + 1] < b for s, b in zip(SEQS, LIMS) for i in range(K - 1))

ALT = ("Two horizontal rows that go to the right towards omega_1. In the top row, labelled C, three increasing "
       "sequences of dots in colour crowd towards three points alpha_1, alpha_2 and alpha_3, each a filled dot with a "
       "ring: the suprema lie in C. In the bottom row, labelled successors, hollow dots crowd towards omega, omega times "
       "2 and omega times 3, which are dashed rings: the limits are not in the set.")


@figure("f3-club-club", size=(FULL * 0.9, 1.7), alt=ALT)
def club(c):
    for y in (1.2, 0):
        c.segment((0, y), (10, y), color="muted", width=0.5)
        c.tick((10, y), length=3.0)
    c.label((10, 1.2), r"\omega_1", pos="right")
    c.label((10, 0), r"\omega_1", pos="right")
    c.label((0, 1.2), "C", pos="left")
    c.text((0, 0), "successors", pos="left", size="footnotesize")
    c.label((9.3, 1.2), r"\cdots", pos="above", color="muted")
    names = [r"\alpha_1", r"\alpha_2", r"\alpha_3"]
    lims = [r"\omega", r"\omega \cdot 2", r"\omega \cdot 3"]
    for s, b, a, w in zip(SEQS, LIMS, names, lims):
        for x in s:
            c.point((x, 1.2), r=1.3, color="accent")
            c.point((x, 0), r=1.3, color="ink", hollow=True)
        c.point((b, 1.2), r=2.0, color="accent")
        c.circle((b, 1.2), 0.13, color="accent", width=0.6)
        c.label((b, 1.2), a, pos="above", size="footnotesize", gap=5.0)
        c.circle((b, 0), 0.13, color="ink", dash="dashed", width=0.5)
        c.label((b, -0.42), w, pos="center", size="footnotesize")
