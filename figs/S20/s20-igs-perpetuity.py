"""S20, Chapter 11, fig:igs-perpetuity (05-igs-money.md).

A perpetuity of 100 a year at 5 %. (a) Bars of the present values 100 / 1.05^k for k = 1 to 40. (b) The partial
sums of these present values as a line, with the dashed limit 100 / 0.05 = 2000. The asserts check the partial sums
against 2000 (1 - 1.05^(-n)) and the value about 1716 after 40 years.
"""
from mhb.figlib import FULL, figure

N = 40
PV = [100 / 1.05 ** k for k in range(1, N + 1)]
S = [sum(PV[:n]) for n in range(1, N + 1)]
assert all(abs(S[n - 1] - 2000 * (1 - 1.05 ** -n)) < 1e-9 for n in range(1, N + 1))
assert abs(S[-1] - 1715.9) < 0.1 and all(s < 2000 for s in S)


@figure("s20-igs-perpetuity", size=(FULL * 0.9, 1.9), panels=2, share=False, aspect="auto", alt="Two graphs for years 1 to 40. Left: bars of the present values of 100 a year at 5 percent, starting at about 95 and shrinking to about 14. Right: their running total, a curve that rises steeply at first and then slowly, reaching about 1716 after 40 years, below a dashed line at 2000.")
def perpetuity(c1, c2):
    c1.axes(0, N + 1, 0, 105, xlabel="k", ylabel="", xticks=[10, 20, 30, 40], yticks=[25, 50, 75, 100])
    for k, v in enumerate(PV, start=1):
        c1.region([(k - 0.4, 0), (k + 0.4, 0), (k + 0.4, v), (k - 0.4, v)], color="accent", k=0.55)
    c2.axes(0, N + 1, 0, 2150, xlabel="n", ylabel="", xticks=[10, 20, 30, 40], yticks=[500, 1000, 1500, 2000])
    c2.path([(0, 2000), (N + 1, 2000)], color="muted", dash="dashed", width=0.8)
    c2.path([(0, 0)] + [(n, s) for n, s in enumerate(S, start=1)], color="accent", width=1.0)
    c2.point((N, S[-1]), color="accent")
    c2.label((N, S[-1]), "1716", pos="below left", size="footnotesize")
