"""A17, Chapter 2, fig:wmin-secular. The secular function of a change of rank one.

alpha = (3, 1, 0) and |v_i|^2 = (5/24, 5/8, 7/6), so phi(x) = 1 + sum |v_i|^2/(alpha_i - x). The graph has poles at
3, 1 and 0 (dashed lines), increases on each piece and tends to 1 (dotted line). Its zeros 7/2, 2 and 1/2 are marked.
The method: the program computes the weights from the formula c_i = -f(alpha_i)/g'(alpha_i) of the chapter, checks
that phi vanishes at the zeros, and checks with numpy that diag(alpha) + vv^T has the eigenvalues 7/2, 2 and 1/2.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

AL = np.array([3.0, 1.0, 0.0])
BE = np.array([3.5, 2.0, 0.5])
f = np.poly(BE)
gp = np.polyder(np.poly(AL))
C = -np.polyval(f, AL) / np.polyval(gp, AL)
assert np.allclose(C, [5 / 24, 5 / 8, 7 / 6]) and np.all(C > 0)
v = np.sqrt(C)
assert np.allclose(np.sort(np.linalg.eigvalsh(np.diag(AL) + np.outer(v, v)))[::-1], BE)


def phi(x):
    return 1 + np.sum(C / (AL - x))


for b in BE:
    assert abs(phi(b)) < 1e-12
assert np.isclose(C.sum(), BE.sum() - AL.sum())

ALT = ("The graph of the secular function for x from -1.5 to 5. The vertical axis stands at x = -1.5. Dashed vertical lines at 0, 1 and 3 are the poles. "
       "On each of the four pieces the graph rises from left to right. It crosses the x axis at 1/2, 2 and 7/2, "
       "marked with dots. A dotted horizontal line at height 1 is the limit at both ends.")

YM = 4.0
SX = 0.75  # the length on the page of one unit of x


@figure("a17-wmin-secular", size=(FULL, 2.4), aspect="auto", alt=ALT)
def secular(cv):
    cv.view(-1.5 * SX - 0.2, 5.0 * SX + 0.6, -YM - 0.2, YM + 0.6)
    cv.axes(-1.5 * SX, 5.0 * SX, -YM, YM, xlabel="x", ylabel=r"\varphi", xticks=[SX * t for t in (0, 1, 3, 4)],
            xticklabels=["0", "1", "3", "4"], yticks=[-2, 1, 2], origin=(-1.5 * SX, 0), zero="", halo=True)
    cv.segment((-1.5 * SX, 1), (5.0 * SX, 1), color="muted", width=style.CTRL, dash="dotted")
    for a in AL:
        cv.segment((SX * a, -YM), (SX * a, YM), color="muted", width=style.CTRL, dash="dashed")
    ends = [-1.5, 0.0, 1.0, 3.0, 5.0]
    for lo, hi in zip(ends[:-1], ends[1:]):
        cv.function(lambda x: phi(x / SX), SX * lo + 1e-3, SX * hi - 1e-3, n=400, ymax=YM, color="accent")
    for b, s in zip(BE, ["7/2", "2", "1/2"]):
        cv.point((SX * b, 0), color="ink", r=2.0)
        cv.label((SX * b, 0), s, pos="below right", size="scriptsize", gap=2.5, halo=True)
