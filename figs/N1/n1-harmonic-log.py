"""N1, Chapter 12, fig:tech-harmonic-log. The harmonic sums against the logarithm.

(a) H_n for n = 1, ..., 20 with the curves ln x and ln x + gamma. (b) The differences H_n - ln n, which decrease toward
gamma. The program checks the values at n = 20 and that the differences decrease and stay above gamma.
"""

import math

from mhb.figlib import FULL, figure, style

G = 0.5772156649015329
N = 20
H = [0.0]
for k in range(1, N + 1):
    H.append(H[-1] + 1 / k)
D = [H[n] - math.log(n) for n in range(1, N + 1)]
assert all(D[i] > D[i + 1] > G for i in range(N - 1))
assert abs(D[-1] - 0.6020) < 1e-4 and abs(D[-1] - G - 0.0248) < 1e-4 and abs(1 / 40 - 0.025) < 1e-12


@figure("n1-harmonic-log", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt="Left: dots for the harmonic sums H_n for n from 1 to 20, which climb slowly, with the curve ln x below them and the curve ln x plus gamma just under them, which they approach. Right: dots for H_n minus ln n, which fall from 1 toward a dashed horizontal line at gamma, about 0.5772.")
def harmonic_log(p, q):
    p.axes(0, 21, 0, 3.8, xlabel="n", ylabel="y", xticks=[1, 5, 10, 15, 20], yticks=[1, 2, 3])
    p.function(math.log, 1, 20.5, color="muted")
    p.function(lambda x: math.log(x) + G, 0.7, 20.5)
    for n in range(1, N + 1):
        p.point((n, H[n]), r=1.3, color="ink")
    p.label((20.5, math.log(20.5)), r"\ln x", pos="below left", size="footnotesize", gap=5)
    p.label((12, math.log(12) + G), r"\ln x + \gamma", pos="above left", size="footnotesize")
    p.caption = r"$H_n$"
    q.axes(0, 21, 0, 1.1, xlabel="n", ylabel="y", xticks=[1, 5, 10, 15, 20], yticks=[G, 1], yticklabels=[r"$\gamma$", r"$1$"])
    q.segment((0, G), (21, G), color="muted", width=style.CONSTR, dash="dashed")
    for n in range(1, N + 1):
        q.point((n, D[n - 1]), r=1.3, color="ink")
    q.caption = r"$H_n - \ln n$"
