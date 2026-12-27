"""F8, Chapter 3, fig:ulpr-saturation. The bars of the numbers n with i in Y_n over ten indices.

The program takes a decreasing chain Y_0, Y_1, ... of sets of indices and checks that the bar over i is an initial
segment of the numbers, so that n(i) is its last element, and that i lies in Y_n exactly when the bar passes n.
"""

from mhb.figlib import FULL, figure, tint

HEIGHT = [2, 1, 3, 0, 2, 4, 3, 5, 4, 6]            # the number of n with i in Y_n, for i = 0, ..., 9
Y = {n: {i for i, k in enumerate(HEIGHT) if k > n} for n in range(8)}
assert all(Y[n + 1] <= Y[n] for n in range(7)) and not Y[7]
for i, k in enumerate(HEIGHT):
    assert [n for n in Y if i in Y[n]] == list(range(k))
LAST = {i: max(n for n in Y if i in Y[n]) for i in Y[0]}
assert len(HEIGHT) == 10 and [i for i in range(10) if i not in LAST] == [3]
assert Y[2] == {2, 5, 6, 7, 8, 9}

ALT = ("Ten indices in a row, with a bar of boxes over each index but the fourth. The boxes of a bar have the numbers "
       "from 0 up to n(i). The numbers of boxes are 2, 1, 3, 0, 2, 4, 3, 5, 4, 6. The dashed line at the height of "
       "the number 2 meets the bars of the six indices in Y_2. The brace on the last bar has the label "
       "n(i) = 5: the formulas phi_0 to phi_5 have a common solution b(i).")


@figure("f8-ulpr-saturation", size=(FULL * 0.9, 2.3), alt=ALT)
def saturation(c):
    w, h = 0.8, 0.52
    for i, k in enumerate(HEIGHT):
        for n in range(k):
            c.rounded_rect(i * w - 0.3, n * h + 0.03, i * w + 0.3, (n + 1) * h - 0.03, 0.05, color="accent", width=0.6,
                           fill=tint("accent", 0.72 if n == 2 else 0.9))
            c.label((i * w, (n + 0.5) * h), str(n), pos="center", size="footnotesize")
        c.point((i * w, -0.12), r=1.7, hollow=k == 0)
    c.segment((-0.7, -0.12), (9 * w + 0.7, -0.12), color="muted", width=0.6)
    c.label((9 * w + 0.75, -0.12), "I", pos="right", size="small", gap=2)
    c.label((-0.75, 2.5 * h), "Y_2", pos="left", size="small", color="accent", gap=2)
    c.segment((-0.7, 2.5 * h), (2 * w - 0.36, 2.5 * h), color="accent", width=0.6, dash="dashed")
    c.segment((2 * w + 0.36, 2.5 * h), (5 * w - 0.36, 2.5 * h), color="accent", width=0.6, dash="dashed")
    c.label((9 * w, -0.12), "i", pos="below", size="small", gap=4)
    c.brace((9 * w + 0.42, 6 * h), (9 * w + 0.42, 0), label=r"n(i) = 5", size="footnotesize")
