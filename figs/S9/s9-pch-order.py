"""S9, Chapter 7, fig:pch-order. The order of two changes does not matter: up 20 % then down 50 % takes 100 to 120 to
60; down 50 % then up 20 % takes 100 to 50 to 60. Both are 100 times 1.2 times 0.5."""

from mhb.figlib import FULL, figure
from s9kit_pch import change_bar


@figure("s9-pch-order", size=(FULL, 1.9), panels=2, share=True, alt="Left: bars 100, 120 and 60. Right: bars 100, 50 and 60. Both end at 60.")
def order(a, b):
    u = 0.032
    assert 100 * 12 // 10 * 5 // 10 == 60 == 100 * 5 // 10 * 12 // 10
    for c, steps in ((a, [(100, 100, "100"), (100, 120, "120"), (120, 60, "60")]),
                     (b, [(100, 100, "100"), (100, 50, "50"), (50, 60, "60")])):
        for k, (p, q, v) in enumerate(steps):
            change_bar(c, -1.25 * k, p, q, u, value_new=v, pct_new="", show_base=False)
    a.caption = r"up $20\,\%$, then down $50\,\%$"
    b.caption = r"down $50\,\%$, then up $20\,\%$"
