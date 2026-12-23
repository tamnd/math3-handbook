"""N16, Chapter 6, fig:gkm-distortion. The density h of G^n x for a random x in one interval of rank n.

For a word with r = q_{n-1}/q_n the density is h(t) = (1 + r)/(1 + rt)^2. The program computes r from the recurrence,
asserts r = 1, 1/2, 1/3 and 106/113 for the four words, the integral 1, and the bounds 1/2 and 2.
"""

from mhb.figlib import FULL, figure

WORDS = ((1,), (7, 15, 1), (1, 1), (3,))


def ratio(word):
    q0, q1 = 0, 1
    for a in word:
        q0, q1 = q1, a * q1 + q0
    return q0, q1


R = []
for w, want in zip(WORDS, ((1, 1), (106, 113), (1, 2), (1, 3))):
    assert ratio(w) == want
    R.append(want[0] / want[1])


def h(r, t):
    return (1 + r) / (1 + r * t) ** 2


for r in R:
    grid = [h(r, (i + 0.5) / 2000) for i in range(2000)]
    assert abs(sum(grid) / 2000 - 1) < 1e-6
    assert all(0.5 - 1e-12 <= h(r, i / 100) <= 2 + 1e-12 for i in range(101))

ALT = ("Four falling curves on the unit interval between dashed level lines at one half and two. The curve of the word "
       "1 runs from 2 to one half. The curve of the word 7, 15, 1 is almost the same. The curves of the words 1, 1 and "
       "3 are flatter.")
DASH = ("solid", "dashed", "solid", "dashed")
COLOR = ("accent", "accent", "ink", "ink")


@figure("n16-gkm-distortion", size=(FULL * 0.72, 2.3), aspect="auto", alt=ALT)
def distortion(c):
    for y in (0.5, 2):
        c.segment((0, y), (1, y), color="muted", width=0.6, dash="dashed")
    c.axes(0, 1, 0, 2.2, xlabel="t", ylabel="h(t)", xticks=[0.5, 1], yticks=[0.5, 1, 2],
           yticklabels=[r"\tfrac12", "1", "2"], over=0.04)
    for r, dash, color in zip(R, DASH, COLOR):
        c.function(lambda t, r=r: h(r, t), 0, 1, n=100, color=color, width=1.2, dash=dash)
    for i, (w, dash, color) in enumerate(zip(WORDS, DASH, COLOR)):
        y = 1.82 - 0.19 * i
        c.segment((0.6, y), (0.7, y), color=color, width=1.2, dash=dash)
        c.label((0.71, y), "(" + ", ".join(map(str, w)) + ")", pos="right", size="footnotesize")
