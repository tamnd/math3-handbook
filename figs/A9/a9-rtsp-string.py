"""A9, Chapter 6, fig:rtsp-string. The string of alpha_2 along alpha_1 in G_2, with the values at h_(alpha_1).

The program builds the 12 roots of G_2 from the Cartan matrix by reflections, finds r and q, and checks the values
-3, -1, 1, 3 and the equation alpha_2(h_(alpha_1)) = r - q.
"""

from mhb.figlib import FULL, figure, tint

A = [[2, -1], [-3, 2]]                                    # the entry (i, j) is alpha_i(h_(alpha_j))


def value(b, i):
    return b[0] * A[0][i] + b[1] * A[1][i]


ROOTS = {(1, 0), (0, 1)}
while True:
    new = {(b[0] - value(b, 0), b[1]) for b in ROOTS} | {(b[0], b[1] - value(b, 1)) for b in ROOTS}
    if new <= ROOTS:
        break
    ROOTS |= new
assert len(ROOTS) == 12
STRING = sorted(b for b in ROOTS if b[1] == 1)
assert STRING == [(0, 1), (1, 1), (2, 1), (3, 1)]
VALUES = [value(b, 0) for b in STRING]
assert VALUES == [-3, -1, 1, 3] and value((0, 1), 0) == 0 - 3

ALT = ("Four boxes in a row with alpha_2, alpha_1 + alpha_2, 2 alpha_1 + alpha_2 and 3 alpha_1 + alpha_2. Under them stand "
       "the values -3, -1, 1 and 3. Arrows labeled e lead from each box to the next on the right, and arrows labeled f "
       "lead back to the left.")


@figure("a9-rtsp-string", size=(FULL, 1.3), alt=ALT)
def string(c):
    w, h, step = 1.15, 0.5, 1.75
    for k, (m, _) in enumerate(STRING):
        x = k * step
        c.rounded_rect(x, 0, x + w, h, 0.06, fill=tint("accent", 0.82), color="accent", width=0.7)
        head = "" if m == 0 else (r"\alpha_1 + " if m == 1 else rf"{m}\alpha_1 + ")
        c.label((x + w / 2, h / 2), head + r"\alpha_2", pos="center", size="footnotesize")
        c.label((x + w / 2, 0), str(VALUES[k]), pos="below", size="footnotesize")
        if k < 3:
            c.arrow((x + w + 0.06, 0.34), (x + step - 0.06, 0.34), color="ink", width=0.8)
            c.label((x + (w + step) / 2, 0.34), "e", pos="above", size="footnotesize")
            c.arrow((x + step - 0.06, 0.16), (x + w + 0.06, 0.16), color="muted", width=0.8)
            c.label((x + (w + step) / 2, 0.16), "f", pos="below", size="footnotesize")
