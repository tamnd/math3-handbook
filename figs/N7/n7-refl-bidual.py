"""N7, Chapter 6, fig:refl-bidual. The vectors s_n = e_1 + ... + e_n of c_0 and the sequence 1 of c_0^{**} = l^inf.

Each s_n lies in c_0, and s_n tends to 1 at each coordinate, but 1 is not in c_0. For a in l^1 with
a_k = 1/(k(k + 1)), phi_a(s_n) = a_1 + ... + a_n = 1 - 1/(n + 1), which tends to sum a_k = 1 = <a, 1>. The program
checks the telescoping sum with fractions.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

K = 14
NMAX = 20
NS = (3, 6, 10)


def a(k):
    return Q(1, k * (k + 1))


VALS = []
s = Q(0)
for n in range(1, NMAX + 1):
    s += a(n)
    assert s == 1 - Q(1, n + 1)
    VALS.append(float(s))

ALT = ("Two panels. Left: for k from 1 to 14, three groups of short stems at each k for the vectors s_3, s_6 and "
       "s_10; each stem has height 1 while k is at most n and 0 after. A dashed line at height 1 marks the "
       "sequence of ones. Right: dots for n from 1 to 20 at the heights 1 - 1/(n + 1), rising from 1/2 towards "
       "the dashed line at height 1.")

COLOURS = {3: "muted", 6: "series2", 10: "series1"}
SHIFT = {3: -0.22, 6: 0, 10: 0.22}


@figure("n7-refl-bidual", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def bidual(left, right):
    left.axes(0, K + 1, 0, 1.25, xlabel="k", ylabel="", xticks=[1, 3, 6, 10, 14], yticks=[1], over=1.0)
    left.segment((0, 1), (K + 1, 1), color="ink", width=0.5, dash="dashed")
    for n in NS:
        for k in range(1, K + 1):
            x = k + SHIFT[n]
            if k <= n:
                left.segment((x, 0), (x, 1), color=COLOURS[n], width=0.7)
                left.point((x, 1), r=0.9, color=COLOURS[n])
            else:
                left.point((x, 0), r=0.7, color=COLOURS[n])
        left.label((n + SHIFT[n], 1), f"s_{{{n}}}", pos="above", size="scriptsize", color=COLOURS[n], gap=2)
    left.label((K + 0.6, 1), r"\mathbf{1}", pos="above", size="scriptsize")
    left.caption = r"$s_3$, $s_6$, $s_{10}$ and $\mathbf{1}$"
    right.axes(0, NMAX + 1, 0, 1.15, xlabel="n", ylabel="", xticks=[1, 5, 10, 15, 20], yticks=[0.5, 1], over=1.2)
    right.segment((0, 1), (NMAX + 1, 1), color="series2", width=0.7, dash="dashed")
    for n in range(1, NMAX + 1):
        right.point((n, VALS[n - 1]), r=1.1, color="series1")
    right.caption = r"$\varphi_a(s_n) = 1 - \frac{1}{n + 1}$"
