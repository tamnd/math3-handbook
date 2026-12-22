"""N13, Chapter 2, fig:hip-hedberg. The two bounds of Hedberg's proof in one case.

n = 1, a = 1/2, p = 4/3, f = the indicator of [-1, 1] and x = 0. Then omega_1 = 2 and Mf(0) = 1, so the near part is at
most (n omega_n / a) r^a = 4 r^(1/2). Here p' = 4 and B = (2 / (2 - 1))^(1/4) = 2^(1/4), and ||f||_p = 2^(3/4), so the
far part is at most B r^(a - n/p) ||f||_p = 2 r^(-1/4). The integral of |y|^(-1/2) over [-1, 1] is 4. The program checks
these numbers and the least sum 4.762 at r = 4^(-4/3) = 0.1575.
"""

from mhb.figlib import figure

n, a, p = 1, 0.5, 4 / 3
q = p / (p - 1)
B = (n * 2 / ((n - a) * q - n)) ** (1 / q)
norm = 2 ** (1 / p)
assert abs(n * 2 / a - 4) < 1e-12 and abs(B * norm - 2) < 1e-12 and abs(a - n / p + 0.25) < 1e-12


def near(r):
    return 4 * r ** 0.5


def far(r):
    return 2 * r ** -0.25


def total(r):
    return near(r) + far(r)


BEST = min((k / 100000 for k in range(1000, 100000)), key=total)
assert abs(BEST - 4 ** (-4 / 3)) < 2e-5 and round(total(BEST), 3) == 4.762 and int(1000 * BEST) == 157

ALT = ("Graphs over 0 < r <= 0.8. The near bound rises from 0, the far bound falls, and their sum is a curve with the "
       "lowest point (0.157, 4.76). A horizontal dashed line at the height 4 marks the integral, below the sum.")


@figure("n13-hip-hedberg", size=(4.0, 2.8), aspect="auto", alt=ALT)
def hedberg(c):
    c.axes(0, 0.8, 0, 7, xlabel="r", ylabel="", xticks=[BEST, 0.8], xticklabels=["0.157", "0.8"], yticks=[4],
           over=0.04)
    c.segment((0, 4), (0.8, 4), color="muted", width=0.6, dash="dashed")
    c.segment((BEST, 0), (BEST, total(BEST)), color="light", width=0.6)
    c.function(near, 0.0001, 0.8, n=800, color="ink", width=1.0)
    c.function(far, 0.01, 0.8, n=800, ymax=7, color="ink", width=1.0, dash="dashed")
    c.function(total, 0.005, 0.8, n=2000, ymax=7, color="accent", width=1.4)
    c.point((BEST, total(BEST)), label="4.762", pos="above", color="accent", size="scriptsize", r=1.5)
    c.label((0.6, near(0.6)), r"4 r^{1/2}", pos="below right", size="scriptsize")
    c.label((0.6, far(0.6)), r"2 r^{-1/4}", pos="below", size="scriptsize")
    c.text((0.55, total(0.55)), "sum", pos="above left", color="accent", size="scriptsize")
