"""C9, Chapter 10, fig:latw-iteration. The widths of Regev's iteration for n = 256.

n = 256, q = 65537, alpha = 1/(sqrt(n) log2(n)^2) = 1/1024. Each step maps the width r to r sqrt(n) / (alpha q),
that is r / 4.0001. The start is 2^(2n) lambda_n = 2^512 lambda_n. The target is sqrt(2n) eta / alpha, with the bound
eta <= sqrt(ln(2n(1 + 1/eps)) / pi) lambda_n for eps = 2^-n, which is 2^17.4347 lambda_n. The program asserts that
alpha q > 2 sqrt(n), the target exponent 17.43, and that the width first falls under the target after 248 steps.
"""

from math import log, log2, pi, sqrt

from mhb.figlib import figure, style

N, Q = 256, 65537
ALPHA = 1 / (sqrt(N) * log2(N) ** 2)
assert ALPHA == 1 / 1024 and ALPHA * Q > 2 * sqrt(N)
STEP = log2(ALPHA * Q / sqrt(N))
assert abs(STEP - 2) < 1e-4
TARGET = log2(sqrt(2 * N) / ALPHA) + 0.5 * log2((log(2 * N) + N * log(2) + log(1 + 2.0 ** -N)) / pi)
assert abs(TARGET - 17.43) < 0.01
WIDTHS = [2 * N]
while WIDTHS[-1] > TARGET:
    WIDTHS.append(WIDTHS[-1] - STEP)
assert len(WIDTHS) - 1 == 248

ALT = ("A falling straight line of dots on a logarithmic scale: the width starts at 2 to the 512 times lambda n at "
       "step 0 and falls by a factor of 4 at each step. A dashed line near 2 to the 17 marks the target, which the "
       "width reaches at step 248.")


@figure("c9-latw-iteration", size=(4.6, 2.4), aspect="auto", alt=ALT)
def iteration(c):
    c.axes(0, 260, 0, 540, xlabel="i", ylabel=r"r_i / \lambda_n", xticks=(0, 50, 100, 150, 200, 248),
           yticks=(128, 256, 384, 512), yticklabels=("2^{128}", "2^{256}", "2^{384}", "2^{512}"), over=8)
    c.segment((0, TARGET), (260, TARGET), color="muted", width=style.CTRL, dash="dashed")
    c.label((262, TARGET), r"2^{17.4}", pos="above left", size="footnotesize", gap=3)
    c.curve([(i, w) for i, w in enumerate(WIDTHS)], color="accent", width=style.VECTOR)
    c.scatter([(i, w) for i, w in enumerate(WIDTHS) if i % 8 == 0 or i == len(WIDTHS) - 1], color="accent", r=1.8)
