"""P4, Chapter 4, fig:mixt-map. The chapter in one diagram.

Four tools on the left, the bound that each gives in the middle, and its use on the right. The program checks that the
boxes do not overlap.
"""

from mhb.figlib import FULL, figure

W1, W2, H = 4.0, 5.9, 0.74
ROWS = [
    (r"\text{coupling}", r"d(t) \le \max_{x, y} \mathbb{P}(T_{x, y} > t)", r"\text{cycle, hypercube}", "series1"),
    (r"\text{strong stationary time}", r"d(t) \le s(t) \le \max_x \mathbb{P}_x(\tau_x > t)",
     r"\text{card shuffles}", "series1"),
    (r"\text{spectral gap}", r"t_{\mathrm{mix}}(\varepsilon) \le \lceil t_{\mathrm{rel}} \log(1/(\varepsilon \pi_{\min})) \rceil", r"\text{reversible chains}", "series2"),
    (r"\text{conductance}", r"t_{\mathrm{mix}}(\tfrac14) \ge 1/(4 \Phi_*)", r"\text{chains with a bottleneck}", "series2"),
]
YS = [-1.26 * i for i in range(len(ROWS))]
assert all(abs(y - z) > H for y, z in zip(YS, YS[1:]))

ALT = ("Four rows, each with a box for a tool, an arrow, a box for its bound on the distance or the mixing time, and "
       "the chains where the chapter uses it. The tools are coupling, strong stationary time, spectral gap and "
       "conductance. A vertical arrow between the last two rows is marked Cheeger.")


@figure("p4-mixt-map", size=(FULL, 2.5), aspect="equal", alt=ALT)
def chapter_map(c):
    c.view(-2.2, 13.6, YS[-1] - 0.6, 0.6)
    for y, (tool, bound, use, col) in zip(YS, ROWS):
        for x, w, text in ((0.0, W1, tool), (6.2, W2, bound)):
            c.rounded_rect(x - w / 2, y - H / 2, x + w / 2, y + H / 2, 0.12, color=col, width=0.6)
            c.label((x, y), text, pos="center", size="footnotesize")
        c.arrow((W1 / 2, y), (6.2 - W2 / 2, y), width=0.6)
        c.label((6.2 + W2 / 2 + 0.15, y), use, pos="right", size="footnotesize")
    c.path([(-1.2, YS[2] - H / 2), (-1.2, YS[3] + H / 2)], width=0.6, arrow="<->")
    c.label((-0.95, (YS[2] + YS[3]) / 2), r"\text{Cheeger}", pos="right", size="scriptsize")
