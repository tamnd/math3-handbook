"""F3, Chapter 7, fig:cho-choice-function. A family of nonempty sets with one point picked from each.

The program draws five sets with 2 to 4 points each. A choice function picks one point of each set; the program picks
the last point drawn in each set, to show that the pick need not follow a rule the reader can guess.
"""

from mhb.figlib import FULL, figure, tint

SIZES = [3, 2, 4, 3, 2]
PICK = [1, 1, 3, 0, 0]
assert all(0 <= p < n for p, n in zip(PICK, SIZES))

ALT = ("Five ovals in a row, the sets X_1 to X_5, with 3, 2, 4, 3 and 2 points. In each oval one point is larger and "
       "in colour, with the label f(X_i) under the oval: the value of the choice function f at that set.")


@figure("f3-cho-choice-function", size=(FULL * 0.85, 2.0), alt=ALT)
def choice_function(c):
    for i, n in enumerate(SIZES):
        x = 1.3 * i
        c.rounded_rect(x - 0.45, -0.1, x + 0.45, 1.5, 0.4, color="ink", width=0.6, fill=tint("muted", 0.92))
        c.label((x, 1.5), f"X_{i + 1}", pos="above", size="footnotesize")
        for j in range(n):
            y = 1.2 - 1.1 * j / max(n - 1, 1) if n > 1 else 0.7
            if j == PICK[i]:
                c.point((x, y), r=2.6, color="accent")
            else:
                c.point((x, y), r=1.4)
        c.label((x, -0.1), f"f(X_{i + 1})", pos="below", size="scriptsize", color="accent")
