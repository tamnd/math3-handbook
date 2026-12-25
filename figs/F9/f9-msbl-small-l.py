"""F9, Chapter 10, fig:msbl-small-l. The reals of L are countably many points, and omega_1 is inaccessible in L."""

from math import gcd

from mhb.figlib import FULL, figure

W = 5.6
POINTS = [(p / q, q) for q in range(2, 12) for p in range(1, q) if gcd(p, q) == 1]
MISSING = 0.355                                   # a real that is not in L
assert len({x for x, _ in POINTS}) == len(POINTS) and min(abs(x - MISSING) for x, _ in POINTS) > 0.007
HEIGHTS = [(0.0, "0"), (0.5, r"\omega"), (1.0, r"\omega_1^{\mathbf{L}}"), (1.5, r"\omega_2^{\mathbf{L}}"),
           (2.5, r"\omega_1"), (3.3, r"\kappa")]
assert [h for h, _ in HEIGHTS] == sorted(h for h, _ in HEIGHTS)

ALT = ("Two panels. Left: a horizontal line with many separate dots on it, of different sizes, and the name \"reals of L\". "
       "One hollow point between the dots has the name \"not in L\". Right: a vertical axis of ordinals with the marks 0, "
       "omega, omega_1 of L, omega_2 of L, omega_1 and kappa from the bottom to the top. A brace "
       "joins the marks from 0 to omega_2 of L and has the word \"countable\". Next to omega_1 are the words "
       "\"inaccessible in L\", and next to kappa is the word \"measurable\".")


@figure("f9-msbl-small-l", size=(FULL * 0.95, 2.1), panels=2, alt=ALT)
def small(a, b):
    y = 1.6
    a.segment((0, y), (W, y), color="ink", width=0.8)
    for x, q in POINTS:
        a.point((x * W, y), color="accent", r=max(0.6, 2.6 - 0.2 * q))
    a.text((W / 2, y + 0.55), "reals of L", pos="center", size="footnotesize", color="accent")
    a.point((MISSING * W, y), color="ink", hollow=True, r=1.7)
    a.segment((MISSING * W, y - 0.1), (MISSING * W, y - 0.55), color="muted", width=0.5)
    a.text((MISSING * W, y - 0.55), "not in L", pos="below", size="footnotesize", gap=2)
    a.point((0, 0), color="white", r=0.1)
    a.point((0, 3.6), color="white", r=0.1)
    b.arrow((0, 0), (0, 3.75), color="ink", width=0.8)
    for h, s in HEIGHTS:
        b.tick((0, h), direction=(1, 0), length=5)
        b.label((0, h), s, pos="left", size="footnotesize", gap=6)
    b.brace((0.35, 1.5), (0.35, 0.0))
    b.text((0.6, 0.75), "countable", pos="right", size="footnotesize", gap=4)
    b.text((0, 2.5), "inaccessible in L", pos="right", size="footnotesize", gap=8)
    b.text((0, 3.3), "measurable", pos="right", size="footnotesize", gap=8)
    a.caption = "the real line"
    b.caption = "the ordinals"
