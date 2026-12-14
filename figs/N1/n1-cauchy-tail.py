"""N1, Chapter 3, fig:cpl-cauchy-tail. The tail of a Cauchy sequence lies in a short interval.

The partial sums s_n = 1 - 1/2 + 1/3 - ... + (-1)^(n+1)/n for n = 1 to 30. For eps = 1/10 and N = 10, every s_n with
n >= N lies between s_10 and s_11, a band of height 1/11 < eps; so any two terms of the tail differ by less than eps.
The figure does not use the limit of the sequence. The method: the program computes the sums with exact fractions
and checks that s_10 <= s_n <= s_11 for 10 <= n <= 400.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

s = [Fraction(0)]
for k in range(1, 401):
    s.append(s[-1] + Fraction((-1) ** (k + 1), k))
N = 10
lo, hi = s[N], s[N + 1]
assert hi - lo == Fraction(1, 11) < Fraction(1, 10)
assert all(lo <= s[n] <= hi for n in range(N, 401))
NMAX = 30

ALT = ("A plot of points over n = 1 to 30 that jump up and down with shrinking jumps, starting at 1 and 0.5. A "
       "dashed vertical line at n = 10 marks N. To its right a shaded band between the heights of the 10th and the "
       "11th points holds all later points. A brace on the right marks the height of the band, less than epsilon.")


@figure("n1-cauchy-tail", size=(FULL, 2.2), aspect="auto", alt=ALT)
def tail(c):
    c.axes(0, NMAX + 0.5, 0.4, 1.05, xlabel="n", ylabel="s_n", xticks=[1, 5, 10, 15, 20, 25, 30], yticks=[0.5, 1],
           origin=(0, 0.4), zero="")
    c.region([(N, float(lo)), (NMAX + 0.5, float(lo)), (NMAX + 0.5, float(hi)), (N, float(hi))], color="accent")
    c.segment((N, 0.4), (N, 1.0), color="ink", width=style.CTRL, dash="dashed")
    c.label((N, 1.0), f"N = {N}", pos="above", size="footnotesize", gap=1)
    c.brace((NMAX + 0.9, float(hi)), (NMAX + 0.9, float(lo)), "< \\varepsilon", size="footnotesize")
    for n in range(1, NMAX + 1):
        c.point((n, float(s[n])), r=1.4, color="accent" if n >= N else "ink")
