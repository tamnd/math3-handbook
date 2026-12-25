"""N13, Chapter 2, fig:hip-constant. The constant of the theorem of Marcinkiewicz for (1, 1) and (2, 2).

C(p) = 2 (p/(p - 1) + p/(2 - p))^(1/p) for 1 < p < 2. The program checks the values of the text at p = 1.1 and
p = 4/3, and finds the least value 6.5275 at p = 1.567.
"""

from mhb.figlib import figure


def C(p):
    return 2 * (p / (p - 1) + p / (2 - p)) ** (1 / p)


assert round(C(1.1), 3) == 19.469 and round(C(4 / 3), 4) == 7.6673
BEST = min((1 + k / 100000 for k in range(1000, 99000)), key=C)
assert round(BEST, 3) == 1.567 and round(C(BEST), 4) == 6.5275

ALT = ("The graph of C(p) for 1 < p < 2, a curve that is open above with vertical asymptotes at p = 1 and p = 2. "
       "The lowest point (1.567, 6.53) is marked.")


@figure("n13-hip-constant", size=(3.7, 2.6), aspect="auto", alt=ALT)
def constant(c):
    c.axes(1, 2, 0, 25, xlabel="p", ylabel="C(p)", xticks=[4 / 3, BEST, 2], xticklabels=[r"\frac43", "1.567", "2"],
           yticks=[10, 20], over=0.07, origin=(1, 0), zero="1")
    c.segment((2, 0), (2, 25), color="muted", width=0.6, dash="dashed")
    c.segment((BEST, 0), (BEST, C(BEST)), color="light", width=0.6)
    c.function(C, 1.05, 1.9999, n=2000, ymax=25, color="accent", width=1.4)
    c.point((BEST, C(BEST)), label="6.53", pos="above", size="scriptsize", r=1.5, color="accent")
