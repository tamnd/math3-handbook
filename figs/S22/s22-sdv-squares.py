"""S22, Chapter 3, fig:sdv-squares.

The list 1, 2, 4, 7, 11 has the mean 5 and the deviations -4, -3, -1, 2 and 6. Each deviation is drawn as a square
with that side: the areas are 16, 9, 1, 4 and 36, with the sum 66 and the mean 13.2. The last, dashed square has the
mean area 13.2; its side, the root of 13.2 = 3.63, is the root-mean-square of the deviations.
"""
from math import sqrt

from mhb.figlib import FULL, figure

X = [1, 2, 4, 7, 11]
M = sum(X) / len(X)
D = [x - M for x in X]
A = [d * d for d in D]
R = sqrt(sum(A) / len(A))
assert M == 5 and D == [-4, -3, -1, 2, 6] and A == [16, 9, 1, 4, 36] and sum(A) == 66 and abs(R - 3.633) < 1e-3
GAP = 0.9


@figure("s22-sdv-squares", size=(FULL, 1.75), alt="Five squares in a row with sides 4, 3, 1, 2 and 6, the sizes of the deviations of the list 1, 2, 4, 7, 11 from its mean 5. Their areas are 16, 9, 1, 4 and 36. A sixth, dashed square has the mean area 13.2 and the side 3.63.")
def squares(c):
    x = 0.0
    for d, a in zip(D, A):
        s = abs(d)
        c.polygon([(x, 0), (x + s, 0), (x + s, s), (x, s)], fill="light", color="accent", width=0.8)
        c.label((x + s / 2, s), f"{d:+.0f}", pos="above", size="footnotesize")
        c.text((x + s / 2, s / 2), str(int(a)), size="footnotesize")
        x += s + GAP
    x += 0.6
    c.polygon([(x, 0), (x + R, 0), (x + R, R), (x, R)], fill="white", color="ink", width=0.8)
    c.segment((x, 0), (x + R, 0), color="ink", width=0.8)
    c.text((x + R / 2, R / 2), "13.2", size="footnotesize")
    c.label((x + R / 2, R), r"\sqrt{13.2} \approx 3.63", pos="above", size="footnotesize")
    c.segment((-0.4, 0), (x + R + 0.4, 0), color="muted", width=0.5)
