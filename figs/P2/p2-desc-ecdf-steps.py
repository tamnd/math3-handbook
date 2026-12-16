"""P2, Chapter 1, fig:desc-ecdf-steps (04-desc-ecdf.md). The empirical distribution function F_10 of the sleep data.

The ten differences of student1908 give a step function with jumps of 1/10, and of 2/10 at 1.3, which occurs
twice. Each step is closed on the left and open on the right. Dashed helpers read off F_10(1) = 0.3 and the
sample quantile of order 0.5, which is 1.3. The program checks both values.
"""

from mhb.figlib import FULL, figure, style

X = [1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4]
S = sorted(X)
N = len(X)


def F(x):
    return sum(v <= x for v in X) / N


VALUES = sorted(set(X))
assert abs(F(1.0) - 0.3) < 1e-12 and abs(F(1.3) - 0.6) < 1e-12 and abs(F(1.29) - 0.4) < 1e-12
assert min(v for v in VALUES if F(v) >= 0.5) == 1.3
LEFT, RIGHT = -0.6, 5.4

ALT = ("A step function over hours from -0.6 to 5.4. It is 0 left of 0, jumps by 0.1 at 0, 0.8, 1.0, 1.2, 1.4, "
       "1.8, 2.4 and 4.6, and by 0.2 at 1.3. Filled dots mark the left end of each step and hollow dots the right "
       "end. Dashed lines show F(1) = 0.3 and the level 0.5 reached first at 1.3.")


@figure("p2-desc-ecdf-steps", size=(FULL, 2.0), aspect="auto", alt=ALT)
def ecdf_steps(a):
    a.axes(LEFT, RIGHT, 0, 1, xlabel="x", ylabel="F_{10}(x)", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[0.3, 0.5, 1.0], yticklabels=["0.3", "0.5", "1"], origin=(LEFT, 0), zero="", over=0.12)
    edges = [LEFT] + VALUES + [RIGHT]
    for i in range(len(edges) - 1):
        x0, x1 = edges[i], edges[i + 1]
        y = F(x0) if i > 0 else 0.0
        a.segment((x0, y), (x1, y), color="accent", width=style.CURVE)
        if i > 0:
            a.point((x0, y), color="accent", r=1.5)
        if i < len(edges) - 2:
            a.point((x1, y), color="accent", hollow=True, r=1.5)
    a.helper((1.0, 0), (1.0, 0.3))
    a.helper((LEFT, 0.3), (1.0, 0.3))
    a.helper((LEFT, 0.5), (1.3, 0.5))
    a.helper((1.3, 0.5), (1.3, 0))
    a.label((1.3, 0.0), "1.3", pos="above right", size="footnotesize")
