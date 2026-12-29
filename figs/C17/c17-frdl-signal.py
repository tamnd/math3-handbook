"""C17, Chapter 4, fig:frdl-signal. The signal of the opening, its denoised version and the dual path.

(a) The data b = (0, 0, 3, 3) and the result u = (1/2, 1/2, 5/2, 5/2) of the least value of
||u - b||^2/2 + sum |u_{i+1} - u_i|, drawn as steps. (b) The sums B_j = b_1 + ... + b_j, the two walls B_j - 1 and
B_j + 1 at the inner points, and the path S_j = u_1 + ... + u_j. The path is the shortest string from (0, 0) to
(4, 6) between the walls; it touches the upper wall at j = 2. The program checks that S is the sum of u, that
S - B = (0, p, 0) with p = (1/2, 1, 1/2), and that each segment of S stays between the walls.
"""

import numpy as np

from mhb.figlib import FULL, figure

B_DATA = np.array([0.0, 0.0, 3.0, 3.0])
U = np.array([0.5, 0.5, 2.5, 2.5])
P = np.array([0.5, 1.0, 0.5])
LAM = 1.0
BS = np.concatenate([[0.0], np.cumsum(B_DATA)])
S = np.concatenate([[0.0], np.cumsum(U)])
assert np.allclose(BS, [0, 0, 0, 3, 6]) and np.allclose(S, [0, 0.5, 1, 3.5, 6])
assert np.allclose(S - BS, [0, *P, 0]) and np.max(np.abs(P)) <= LAM
D = np.diff(U)
assert np.allclose(U - B_DATA, -(np.concatenate([[0.0], P]) - np.concatenate([P, [0.0]])))   # u = b - D^T p
assert abs(0.5 * np.sum((U - B_DATA) ** 2) + LAM * np.sum(np.abs(D)) - 2.5) < 1e-15
LOW = BS - LAM
HIGH = BS + LAM
LOW[0], LOW[4], HIGH[0], HIGH[4] = 0, 6, 0, 6
for j in range(4):                                   # the string between the walls, checked on each piece
    for s in np.linspace(0, 1, 101):
        y = (1 - s) * S[j] + s * S[j + 1]
        lo = (1 - s) * LOW[j] + s * LOW[j + 1]
        hi = (1 - s) * HIGH[j] + s * HIGH[j + 1]
        assert lo - 1e-12 <= y <= hi + 1e-12
assert abs(S[2] - HIGH[2]) < 1e-15

ALT = ("Two panels. (a) Four data values 0, 0, 3, 3 drawn as grey steps, and the smoothed values 1/2, 1/2, 5/2, 5/2 "
       "drawn as thick steps inside them. (b) Two dashed broken lines, the walls, from (0, 0) to (4, 6), and between "
       "them a thick path of two straight pieces that touches the upper wall at the middle point.")


def steps(panel, vals, **kw):
    for i, y in enumerate(vals):
        panel.segment((i + 0.55, y), (i + 1.45, y), **kw)
        panel.point((i + 1, y), r=1.3, color=kw.get("color", "ink"))


@figure("c17-frdl-signal", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def signal(a, b):
    a.view(-0.2, 4.9, -0.7, 3.9)
    a.axes(0, 4.5, 0, 3.4, xlabel="i", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 3])
    steps(a, B_DATA, color="muted", width=1.6)
    steps(a, U, color="accent", width=1.2)
    a.label((1.0, 0.0), "b", pos="above", size="footnotesize", color="muted")
    a.label((1.0, 0.5), "u", pos="above", size="footnotesize", color="accent")
    a.caption = r"the data $b$ and the result $u$"
    b.view(-0.3, 4.6, -1.6, 7.4)
    b.axes(0, 4.2, -1.2, 6.8, xlabel="j", ylabel="", xticks=[1, 2, 3, 4], yticks=[2, 4, 6])
    b.polyline(list(zip(range(5), LOW)), color="muted", width=0.7, dash="dashed")
    b.polyline(list(zip(range(5), HIGH)), color="muted", width=0.7, dash="dashed")
    b.polyline(list(zip(range(5), S)), color="accent", width=1.2)
    for j in range(5):
        b.point((j, S[j]), r=1.4, color="accent")
    b.label((3, HIGH[3]), r"B + 1", pos="left", size="footnotesize", color="muted")
    b.label((3, LOW[3]), r"B - 1", pos="right", size="footnotesize", color="muted")
    b.label((2.5, 2.25), "S", pos="right", size="footnotesize", color="accent")
    b.caption = r"the path $S$ of the sums of $u$ between two walls"
