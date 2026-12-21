"""P4, Chapter 2, fig:cmc-coupling. Two copies of the reflected walk that move together after they meet.

The reflected walk with p = 0.4 starts at 0 (X) and at 8 (Y). Up to their first meeting time T the two copies move
independently, each with its own uniform; from T on, Y copies the steps of X. The program draws 80 steps from numpy
seed 4, two uniforms per step. It checks that the copies first meet at T = 33, in the state 1, and that they are
equal after T.
"""

import numpy as np

from mhb.figlib import FULL, figure

P, STEPS = 0.4, 80
rng = np.random.default_rng(4)
X, Y, T = [0], [8], None
for n in range(1, STEPS + 1):
    u, v = rng.random(2)
    X.append(X[-1] + 1 if u < P else max(X[-1] - 1, 0))
    if T is None:
        Y.append(Y[-1] + 1 if v < P else max(Y[-1] - 1, 0))
        if X[-1] == Y[-1]:
            T = n
    else:
        Y.append(X[-1])
assert T == 33 and X[T] == 1 and all(X[n] != Y[n] for n in range(T))
assert X[T:] == Y[T:]

if __name__ == "__main__":
    print(f"T = {T}, state {X[T]}, max of Y before T {max(Y[:T])}")

ALT = ("Two step paths over 80 steps. One starts at 0 and one at 8. They move apart and together until step 33, "
       "where both are at 1 and a dot marks the meeting. After that a single path continues.")


@figure("p4-cmc-coupling", size=(FULL, 2.0), aspect="auto", alt=ALT)
def coupling(c):
    top = max(max(X), max(Y)) + 1
    c.axes(0, STEPS, 0, top, xlabel="n", ylabel="", xticks=[20, 40, 60, 80], yticks=[0, 4, 8], over=2,
           origin=(0, 0))
    c.curve([(n, X[n]) for n in range(T + 1)], color="series1", width=0.8)
    c.curve([(n, Y[n]) for n in range(T + 1)], color="series2", width=0.8)
    c.curve([(n, X[n]) for n in range(T, STEPS + 1)], color="ink", width=0.8)
    c.point((T, X[T]), r=1.8)
    c.label((T + 0.6, X[T] - 0.45), "T", pos="right", size="footnotesize")
    c.label((5.5, 9.8), "Y_0 = 8", pos="right", color="series2", size="footnotesize")
    c.label((1, 0), "X_0 = 0", pos="above right", color="series1", size="footnotesize")
