"""C3, Chapter 2, fig:bks-stochastic. The sum of n ones in half precision and in bfloat16.

The program adds n ones from left to right, rounding each partial sum to half precision with rounding to nearest,
to bfloat16 with rounding to nearest, and to half precision with stochastic rounding from random.Random(1), with
the Python copy of Format.Round and Format.RoundStochastic. It checks that the sums with rounding to nearest stop
at 2048 (half) and 256 (bfloat16), as fpa.TestSumOnes does, and that the stochastic sum stays within 4 percent of
n for n from 256 to 4096."""

from _c3 import BFLOAT16, HALF, round_format
import random

from mhb.figlib import WIDE, figure

N = 4096
rng = random.Random(1)
sh, sb, ss = 0.0, 0.0, 0.0
H, B, S = [0.0], [0.0], [0.0]
for n in range(1, N + 1):
    sh = round_format(sh + 1, *HALF)
    sb = round_format(sb + 1, *BFLOAT16)
    ss = round_format(ss + 1, *HALF, rng=rng)
    H.append(sh)
    B.append(sb)
    S.append(ss)
assert H[N] == 2048 and H[2048] == 2048 and H[2047] == 2047 and B[N] == 256 and B[256] == 256
assert all(abs(S[n] - n) <= 0.04 * n for n in range(256, N + 1)), max(abs(S[n] - n) / n for n in range(256, N + 1))

ALT = ("A plot of the computed sum against the number n of ones, both from 0 to 4096. The exact sum is the grey "
       "diagonal. The sum in half precision with rounding to nearest (black) follows it up to 2048 and then stays "
       "flat at 2048. The sum in bfloat16 with rounding to nearest (grey, dashed) is flat at 256 from n = 256 on. "
       "The sum with stochastic rounding (accent) wanders close to the diagonal up to 4096.")


@figure("c3-bks-stochastic", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def stochastic(c):
    c.axes(0, 4300, 0, 4300, xlabel="n", ylabel="sum", xticks=[0, 1024, 2048, 3072, 4096],
           yticks=[0, 1024, 2048, 3072, 4096], origin=(0, 0), zero="", grid=True, over=100)
    step = 16
    c.curve([(0, 0), (N, N)], color="muted", width=0.5)
    c.curve([(n, B[n]) for n in range(0, N + 1, step)], color="muted", width=0.9, dash="dashed")
    c.curve([(n, S[n]) for n in range(0, N + 1, step)], color="accent", width=0.9)
    c.curve([(n, H[n]) for n in range(0, N + 1, step)], color="ink", width=1.0)
    c.text((3300, 2048), "half, to nearest", pos="above", size="footnotesize", gap=3)
    c.text((3300, 256), "bfloat16, to nearest", pos="above", size="footnotesize", color="muted", gap=3)
    c.text((3000, S[3000]), "half, stochastic", pos="above left", size="footnotesize", color="accent", gap=5)
