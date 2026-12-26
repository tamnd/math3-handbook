"""C9, Chapter 10, fig:latw-smoothing. The coset mass rho_s(Z + x) / s for three widths s.

f_s(x) = (1/s) sum_k exp(-pi (k + x)^2 / s^2). By the Poisson summation formula f_s(x) = sum_k exp(-pi s^2 k^2)
cos(2 pi k x), so its largest distance from 1 is 2 sum_{k >= 1} exp(-pi s^2 k^2). The program asserts:
f_0.4(0) = 2.5, f_0.4(1/2) = 0.0369; |f_1 - 1| <= 0.0864348 with equality at x = 0; |f_2 - 1| <= 6.97468e-6.
"""

from math import exp, pi

from mhb.figlib import figure, style


def f(s, x):
    return sum(exp(-pi * (k + x) ** 2 / s ** 2) for k in range(-12, 13)) / s


def gap(s):
    return 2 * sum(exp(-pi * s * s * k * k) for k in range(1, 12))


XS = [i / 200 for i in range(201)]
assert abs(f(0.4, 0) - 2.5) < 1e-6 and abs(f(0.4, 0.5) - 0.0369) < 5e-5
assert abs(gap(1) - 0.0864348) < 1e-7 and abs(f(1, 0) - 1 - gap(1)) < 1e-12
assert max(abs(f(1, x) - 1) for x in XS) <= gap(1) + 1e-12
assert abs(gap(2) - 6.97468e-6) < 1e-11 and max(abs(f(2, x) - 1) for x in XS) <= gap(2) + 1e-12

ALT = ("Three curves over x from 0 to 1. The dotted curve for s = 0.4 starts at 2.5, falls nearly to 0 at x = 1/2 "
       "and rises back to 2.5. The solid dark curve for s = 1 waves a little around 1. The accent curve for s = 2 "
       "is a flat line at 1.")


@figure("c9-latw-smoothing", size=(4.6, 2.4), aspect="auto", alt=ALT)
def smoothing(c):
    c.axes(0, 1, 0, 2.6, xlabel="x", ylabel="", xticks=(0, 0.5, 1), xticklabels=("0", r"\tfrac12", "1"),
           yticks=(1, 2), over=0.05)
    c.segment((0, 1), (1, 1), color="light", width=style.GRID)
    c.path([(x, f(0.4, x)) for x in XS], color="ink", width=style.VECTOR, dash="dotted")
    c.path([(x, f(1, x)) for x in XS], color="ink", width=style.VECTOR)
    c.curve([(x, f(2, x)) for x in XS], color="accent")
    c.label((0.86, f(0.4, 0.86)), "s = 0.4", pos="left", size="footnotesize", halo=True, gap=5)
    c.label((0.08, f(1, 0.08)), "s = 1", pos="above right", size="footnotesize", halo=True, gap=3)
    c.label((0.5, 1), "s = 2", pos="below", color="accent", size="footnotesize", halo=True, gap=7)
