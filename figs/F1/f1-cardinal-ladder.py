"""F1, Chapter 10, fig:cardinal-ladder. The ladder of sizes: finite sets, N, P(N), P(P(N)), ...

Each rung is a size, with sets of that size beside it, and each arrow up means "smaller than" (Cantor's theorem). The
method: the program checks the finite part of the claims that it can compute, that the power set of a set with n
elements has 2^n > n elements for n = 0, ..., 6, and it lays the rungs out evenly from the bottom.
"""

from mhb.figlib import figure, style

for n in range(7):
    assert 2 ** n > n

RUNGS = [
    (r"0, 1, 2, 3, \dots", "finite sets"),
    (r"\mathbb{N} \approx \mathbb{Z} \approx \mathbb{Q}", "countably infinite"),
    (r"\mathcal{P}(\mathbb{N}) \approx \mathbb{R}", "the continuum"),
    (r"\mathcal{P}(\mathcal{P}(\mathbb{N}))", ""),
    (r"\mathcal{P}(\mathcal{P}(\mathcal{P}(\mathbb{N})))", ""),
]

ALT = ("A ladder with five rungs, from the bottom: the finite sizes 0, 1, 2, 3; N, Z and Q; the power set of N "
       "and R; the power set of the power set of N; and one more power set. Arrows between the rungs point up, and "
       "the ladder continues above the top rung.")

G = 0.55


@figure("f1-cardinal-ladder", size=(3.3, 2.9), alt=ALT)
def ladder(c):
    top = (len(RUNGS) - 1) * G + 0.45
    c.segment((-0.3, -0.2), (-0.3, top), color="muted", width=style.CTRL)
    c.segment((0.3, -0.2), (0.3, top), color="muted", width=style.CTRL)
    c.label((0.0, top + 0.05), r"\vdots", pos="above", color="muted")
    for i, (sets, words) in enumerate(RUNGS):
        y = i * G
        c.segment((-0.3, y), (0.3, y), color="accent" if i else "muted", width=style.CURVE)
        c.label((0.45, y), sets, pos="right")
        if words:
            c.text((-0.45, y), words, pos="left", color="muted", size="footnotesize")
        if i:
            c.arrow((0.0, y - G + 0.07), (0.0, y - 0.07), color="ink", width=style.CTRL)
