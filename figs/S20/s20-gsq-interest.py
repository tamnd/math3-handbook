"""S20, Chapter 4, fig:gsq-interest (05-gsq-uses.md).

Lan's simple interest 1000 + 50n (hollow dots on a dashed line) and Minh's compound interest 1000 * 1.05^n
(filled dots, with the curve 1000 * 1.05^x dotted) every 5 years for n = 0 to 30.
"""
from mhb.figlib import FULL, figure

YRS = list(range(0, 31, 5))
LAN = [(n, 1000 + 50 * n) for n in YRS]
MINH = [(n, 1000 * 1.05 ** n) for n in YRS]
assert LAN[-1][1] == 2500 and abs(MINH[-1][1] - 4321.94) < 0.01 and abs(MINH[2][1] - 1628.89) < 0.01
assert all(m[1] >= l[1] for l, m in zip(LAN, MINH))


@figure("s20-gsq-interest", size=(FULL * 0.8, 2.4), aspect="auto", alt="Axes with years from 0 to 30 and amounts from 0 to 4500. Hollow dots for Lan lie on a straight dashed line from 1000 to 2500. Filled dots for Minh start at 1000 and bend upwards to about 4322 at 30 years.")
def interest(c):
    c.axes(0, 31, 0, 4600, xlabel="\\text{years}", ylabel="", xticks=YRS[1:], yticks=[1000, 2000, 3000, 4000])
    c.function(lambda x: 1000 + 50 * x, 0, 30, color="muted", dash="dashed", width=0.7)
    c.function(lambda x: 1000 * 1.05 ** x, 0, 30, color="accent", dash="dotted", width=0.7)
    for p in LAN:
        c.point(p, color="ink", hollow=True, r=2.6)
    for p in MINH:
        c.point(p, color="accent", r=2.4)
    c.label((27.5, 2375), "\\text{Lan}", pos="below right", size="footnotesize")
    c.label((25, MINH[-2][1]), "\\text{Minh}", pos="above left", size="footnotesize", color="accent")
