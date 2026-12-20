"""S22, Chapter 2, fig:dst-balance.

The list 1, 2, 4, 7, 11 as weights on a beam over a number line from 0 to 12. The beam rests on a wedge at the mean
5. The deviations -4, -3, -1, 2 and 6 are drawn as arrows from the mean; they add up to 0.
"""
from mhb.figlib import FULL, figure

X = [1, 2, 4, 7, 11]
M = sum(X) / len(X)
D = [x - M for x in X]
assert M == 5 and D == [-4, -3, -1, 2, 6] and sum(D) == 0


@figure("s22-dst-balance", size=(FULL, 1.9), alt="A beam over a number line from 0 to 12 with weights at 1, 2, 4, 7 and 11. A wedge under the beam sits at 5, the mean. Arrows from 5 to the weights are labelled -4, -3, -1, +2 and +6.")
def balance(c):
    c.segment((0, 0), (12, 0), width=0.9)
    for t in range(13):
        c.tick((t, 0), (0, 1))
        if t != M:  # the wedge and its words "mean 5" name the point 5
            c.label((t, 0), str(t), pos="below", size="footnotesize", gap=2.6)
    c.polygon([(M, 0), (M - 0.3, -0.9), (M + 0.3, -0.9)], fill="light", color="ink", width=0.5)
    for k, (x, d) in enumerate(zip(X, D)):
        c.point((x, 0.25))
        y = 0.8 + 0.4 * k
        c.helper((x, 0.25), (x, y))
        c.arrow((M, y), (x, y), color="accent")
        c.text((x, y), f"{d:+.0f}".replace("-", "−"), pos="left" if d < 0 else "right", size="footnotesize")
    c.segment((M, 0.6), (M, 2.6), color="muted", width=0.5)
    c.text((M, -0.9), "mean 5", pos="below", size="footnotesize")
