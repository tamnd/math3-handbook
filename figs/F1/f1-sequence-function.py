"""F1, Chapter 5, fig:fun-sequence-function. A sequence is a function on N: the sequence a_n = 1/(n + 1).

The graph of the sequence is a set of separate points (n, a_n), one above each natural number, with no curve between
them. The method: the program computes a_n for n = 0 to 9 and checks that the values decrease toward 0.
"""

from mhb.figlib import figure

N = 10
S = 2.0  # the vertical scale: one unit of value is two units of the picture
A = [1 / (n + 1) for n in range(N)]
assert all(A[k] > A[k + 1] > 0 for k in range(N - 1))

ALT = ("Axes with n from 0 to 9 on the horizontal axis and values from 0 to 1 on the vertical axis. Ten separate dots "
       "at heights 1, 1/2, 1/3 and so on, falling toward the axis.")


@figure("f1-sequence-function", size=(3.6, 1.9), alt=ALT)
def sequence(c):
    c.axes(0, 9.3, 0, 2.2, xlabel="n", ylabel="a_n", xticks=list(range(1, N)), yticks=[1, 2],
           yticklabels=[r"\tfrac12", "1"])
    for n, v in enumerate(A):
        c.helper((n, 0), (n, S * v))
        c.point((n, S * v), color="accent", r=2.0)
    c.label((1, S * A[1]), r"a_1 = \tfrac12", pos="above right", size="footnotesize")
