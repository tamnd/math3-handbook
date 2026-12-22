"""P4, Chapter 3, fig:drift-map. The chapter in one diagram.

Four boxes for test functions on the left, four boxes for what they prove on the right, and a note on each arrow. The
program checks that the boxes do not overlap.
"""

from mhb.figlib import FULL, figure

W, H = 4.6, 0.66
ROWS = [
    (r"\text{minimal } u \ge 0, \, u = c + Pu \text{ off } A", r"\mathbb{P}_x(\tau_A < \infty), \ \mathbb{E}_x[\tau_A]",
     r"\text{iterate the system}", "ink"),
    (r"\text{bounded, superharmonic off } F", r"\text{transient}", r"\text{smaller outside } F", "ink"),
    (r"\text{drift} \le 0 \text{ off } F", r"\text{recurrent}", r"V \to \infty", "series1"),
    (r"\text{drift} \le -\varepsilon \text{ off } F", r"\text{positive recurrent}", r"PV < \infty \text{ on } F",
     "series1"),
    (r"\text{drift} \le -g + b \mathbf{1}_F", r"\pi(g) \le b \, \pi(F)", r"\text{sum over time}", "series1"),
]
YS = [-1.05 * i for i in range(len(ROWS))]
assert all(abs(y - z) > H for y, z in zip(YS, YS[1:]))

ALT = ("Five rows, each with a box, an arrow and a second box. The minimal nonnegative solution of u = c + Pu "
       "off A gives hitting probabilities and mean hitting times. A bounded function that is superharmonic off F "
       "and smaller outside F gives transience. Drift at most 0 off F with V to infinity gives recurrence. "
       "Drift at most minus epsilon off F gives positive recurrence. Drift at most -g plus b on F "
       "bounds the stationary mean of g.")


@figure("p4-drift-map", size=(FULL, 2.6), aspect="equal", alt=ALT)
def chapter_map(c):
    c.view(-2.6, 11.2, YS[-1] - 0.6, 0.6)
    for y, (left, right, note, col) in zip(YS, ROWS):
        for x, text in ((0.0, left), (8.6, right)):
            c.rounded_rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, 0.12, color=col, width=0.6)
            c.label((x, y), text, pos="center", size="footnotesize")
        c.arrow((W / 2, y), (8.6 - W / 2, y), width=0.6)
        c.label((4.3, y), note, pos="above", size="scriptsize")
