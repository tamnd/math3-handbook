"""G7, Chapter 8, fig:cdiv-duality. The degree axis for genus 4 and the reflection D -> K - D.

The reflection sends the degree d to 2g - 2 - d. The program checks that it fixes g - 1 and exchanges the degrees below 0
with those above 2g - 2.
"""

from mhb.figlib import WIDE, figure, style

G = 4
TOP = 2 * G - 2
A, B = -4, 10
assert TOP - (G - 1) == G - 1 and A + B == TOP
assert all((d < 0) == (TOP - d > TOP) for d in range(A, B + 1))

ALT = ("An axis of degrees from -4 to 10 with larger dots at 0, at g - 1 = 3 and at 2g - 2 = 6, for g = 4. Arcs join "
       "the degrees -2 and 8 and the degrees 1 and 5, symmetric about 3. To the left of 0 the dimension l(D) is 0, "
       "and to the right of 6 the dimension l(K - D) is 0.")


@figure("g7-cdiv-duality", size=(WIDE * 0.95, 1.75), alt=ALT, aspect="auto")
def duality(c):
    c.view(A - 0.8, B + 1.6, -2.6, 4.0)
    c.segment((G - 1, -0.3), (G - 1, 3.6), color="muted", width=style.CONSTR, dash="dashed")
    c.region([(0, -0.25), (TOP, -0.25), (TOP, 0.25), (0, 0.25)])
    c.arrow((A - 0.5, 0), (B + 0.8, 0), color="ink", width=style.AXIS)
    c.label((B + 0.8, 0), r"\deg D", pos="above", size="footnotesize", gap=5)
    for d in range(A, B + 1):
        c.point((d, 0), color="ink", r=1.2)
    for d, name in ((0, "0"), (G - 1, "g - 1"), (TOP, "2g - 2")):
        c.point((d, 0), color="ink", r=1.8)
        c.label((d, 0), name, pos="below", size="footnotesize", gap=6)
    for d, h in ((-2, 3.0), (1, 1.6)):
        m, r = G - 1, G - 1 - d
        n = 60
        pts = [(m - r * (1 - 2 * i / n), 0.35 + h * (1 - (1 - 2 * i / n)**2)) for i in range(n + 1)]
        c.path(pts, color="accent", width=style.VECTOR, arrow="<->")
    c.label((-2.4, -1.9), "l(D) = 0", pos="center", size="footnotesize")
    c.label((TOP + 2.7, -1.9), "l(K - D) = 0", pos="center", size="footnotesize")
    c.label((G - 1, 3.35), r"D \mapsto K - D", pos="above right", size="footnotesize", color="accent", gap=5)
