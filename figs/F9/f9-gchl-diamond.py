"""F9, Chapter 3, fig:gchl-diamond. A subset A of omega_1 and the guesses at three places."""

from mhb.figlib import FULL, figure

W1 = 8.2
A = [(0.3, 0.9), (1.3, 1.6), (2.4, 3.3), (3.9, 4.3), (5.0, 5.6), (6.3, 6.6), (7.0, 7.7)]
PLACES = [1.9, 4.6, 6.0]                       # alpha_1, alpha_2, alpha_3


def cut(s, a):                                 # the part of s below a
    return [(u, min(v, a)) for u, v in s if u < a]


GUESS = [cut(A, PLACES[0]), [(0.3, 0.6), (1.3, 1.6), (2.0, 2.7), (3.5, 4.3)], cut(A, PLACES[2])]
CAUGHT = [g == cut(A, a) for g, a in zip(GUESS, PLACES)]
assert CAUGHT == [True, False, True] and all(v <= a for g, a in zip(GUESS, PLACES) for _, v in g)

ALT = ("The upper line runs from 0 to omega_1, and its thick parts are the set A. Three dashed vertical lines mark the "
       "places alpha_1, alpha_2 and alpha_3. Below, three shorter lines end at these places and show the guesses. The "
       "first and the third have the same thick parts as A below the place. The second has other thick parts.")


@figure("f9-gchl-diamond", size=(FULL * 0.95, 1.95), alt=ALT)
def diamond(c):
    c.segment((0, 0), (W1, 0), color="muted", width=0.6)
    for u, v in A:
        c.segment((u, 0), (v, 0), color="accent", width=2.8)
    c.tick((0, 0), length=6)
    c.tick((W1, 0), length=6)
    c.label((0, 0), "A", pos="left", size="footnotesize", gap=8)
    c.label((W1, 0), r"\omega_1", pos="right", size="footnotesize", gap=5)
    for k, (a, g, ok) in enumerate(zip(PLACES, GUESS, CAUGHT), 1):
        y = -0.8 * k
        c.segment((a, 0), (a, y), color="muted", width=0.6, dash="dashed")
        c.tick((a, 0), length=6)
        c.label((a, 0), r"\alpha_%d" % k, pos="above", size="footnotesize", gap=5)
        c.segment((0, y), (a, y), color="muted", width=0.6)
        for u, v in g:
            c.segment((u, y), (v, y), color="accent" if ok else "ink", width=2.8)
        c.tick((0, y), length=6)
        c.tick((a, y), length=6)
        c.label((0, y), r"A_{\alpha_%d}" % k, pos="left", size="footnotesize", gap=8)
        c.label((a, y), (r"= A \cap \alpha_%d" if ok else r"\ne A \cap \alpha_%d") % k, pos="right",
                size="footnotesize", gap=6)
