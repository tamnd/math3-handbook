"""F13, Chapter 7, fig:dial-opening. A function with the first values 5, 3, 2, 2 and the value 0 at the place 1000, and the
two ways to a place i with f(i) <= f(i + 1).
"""

from mhb.figlib import FULL, figure


def f(n):
    return {0: 5, 1: 3, 1000: 0}.get(n, 2)


WALK = [0]
while not f(WALK[-1]) <= f(WALK[-1] + 1):
    WALK.append(WALK[-1] + 1)
LOW = min(range(2000), key=f)
assert WALK == [0, 1, 2] and LOW == 1000

HI = 2.3
ALT = ("Points over the places 0 to 6, then a gap, then the places 999, 1000 and 1001. The heights are 5, 3, 2 and then always 2, but at "
       "the place 1000 the height is 0. Below the axis two arrows go from 0 to 1 and from 1 to 2, with the words: second "
       "proof, stops at 2. An arrow from above points to the place 1000, with the words: first proof, the smallest value.")


@figure("f13-dial-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx, y0, dy = 0.9, 1.05, 1.45, 0.66
    at = {n: x0 + dx * n for n in range(7)} | {999: 9.9, 1000: 10.95, 1001: 12.0}
    c.segment((0.4, y0), (7.75, y0), color="muted", width=0.5)
    c.segment((9.35, y0), (12.7, y0), color="muted", width=0.5)
    c.label((8.55, y0), r"\cdots", pos="center", color="muted")
    c.label((8.55, y0 + 2 * dy), r"\cdots", pos="center", color="muted")
    for n, x in at.items():
        c.segment((x, y0 - 0.06), (x, y0 + 0.06), color="muted", width=0.5)
        c.label((x, y0 - 0.3), str(n), pos="center", size="footnotesize", color="muted")
        hit = n in (WALK[-1], LOW)
        if f(n):
            c.segment((x, y0), (x, y0 + dy * f(n)), color="light", width=0.6)
        c.point((x, y0 + dy * f(n)), color="accent" if hit else "ink")
        c.label((x + 0.12, y0 + dy * f(n) + 0.24), str(f(n)), pos="center", size="footnotesize", color="accent" if hit else "ink")
    for a, b in zip(WALK, WALK[1:]):
        c.arrow((at[a] + 0.1, 0.8), (at[b] - 0.1, 0.8), color="accent", width=0.9)
    c.text((x0 - 0.1, 0.35), "second proof: walk from the left, stop at 2", pos="right", size="footnotesize", color="accent", gap=0)
    c.arrow((at[LOW], y0 + 3.55 * dy), (at[LOW], y0 + 0.95 * dy), color="accent", width=0.9)
    c.text((at[LOW], y0 + 4.45 * dy), "first proof:", size="footnotesize", color="accent")
    c.text((at[LOW], y0 + 3.85 * dy), "the smallest value", size="footnotesize", color="accent")
