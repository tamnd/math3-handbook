"""S15, Chapter 10, fig:mm-revenue (04-mm-best-price.md).

(a) The revenue R(p) = p(100 - 2p) for 0 <= p <= 50, with the top (25, 1250). (b) The profit G(p) = (p - 10)(100 - 2p)
for 10 <= p <= 50, with the top (30, 800); the revenue is drawn muted for comparison.
"""
from mhb.figlib import FULL, figure

R = lambda p: p * (100 - 2 * p)
G = lambda p: (p - 10) * (100 - 2 * p)
assert R(25) == 1250 and G(30) == 800


@figure("s15-mm-revenue", size=(FULL, 2.3), panels=2, share=True, aspect="auto", alt="Two panels. The first shows a downward arch over prices 0 to 50 with its top at price 25 and revenue 1250. The second shows a lower arch over prices 10 to 50 with its top at price 30 and profit 800, and the first arch in grey.")
def revenue(a, b):
    for panel in (a, b):
        panel.axes(-2, 56, -80, 1420, xlabel="p", ylabel="", xticks=[10, 25, 30, 50], yticks=[400, 800, 1250], grid=True)
    a.function(R, 0, 50, color="ink")
    a.segment((25, 0), (25, 1250), color="muted", dash="dashed")
    a.point((25, 1250), "(25, 1250)", pos="above right", color="accent")
    a.caption = "revenue"
    b.function(R, 0, 50, color="muted", dash="dashed")
    b.function(G, 10, 50, color="ink")
    b.segment((30, 0), (30, 800), color="muted", dash="dashed")
    b.point((30, 800), "(30, 800)", pos="above left", color="accent")
    b.caption = "profit"
