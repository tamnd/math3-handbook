"""S20, Chapter 2, fig:ari-two-terms (02-ari-nth-term.md).

From a_4 = 17 to a_10 = 35 there are 6 steps, so each step is 18 / 6 = 3. Going back 3 steps from a_4 gives
a_1 = 8. The terms a_1 to a_10 sit on a number line; the given terms are filled, the found ones are open.
"""
from mhb.figlib import FULL, figure

a4, a10 = 17, 35
d = (a10 - a4) / (10 - 4)
a1 = a4 - 3 * d
terms = [a1 + (n - 1) * d for n in range(1, 11)]
assert d == 3 and a1 == 8 and terms[3] == 17 and terms[9] == 35


def hop(c, x0, x1, color, dash="solid"):
    pts = [(x0 + t / 16 * (x1 - x0), 0.15 + 0.9 * 4 * (t / 16) * (1 - t / 16)) for t in range(17)]
    c.path(pts, color=color, arrow="->", dash=dash)


@figure("s20-ari-two-terms", size=(FULL, 1.5), alt="A number line from 6 to 36. Filled dots at 17, marked a 4, and at 35, marked a 10. Six equal hops of 3 lead from 17 to 35 through open dots at 20, 23, 26, 29 and 32. Three dashed hops lead back from 17 to 14, 11 and 8, marked a 1. A brace under the line from 17 to 35 says 6 steps make 18.")
def two_terms(c):
    c.number_line(6, 36, 1, every=2, size="scriptsize")
    for n, x in enumerate(terms, start=1):
        if n < 4:
            hop(c, x + d, x, "muted", dash="dashed")
        elif n < 10:
            hop(c, x, x + d, "accent")
    for n, x in enumerate(terms, start=1):
        given = n in (4, 10)
        c.point((x, 0), color="accent" if given or n == 1 else "muted", hollow=not given, r=2.3)
        if n in (1, 4, 10):
            c.label((x, 1.2), f"a_{{{n}}}", pos="above", size="footnotesize")
    c.brace((35, -0.75), (17, -0.75), r"6 \cdot d = 18", size="footnotesize")
