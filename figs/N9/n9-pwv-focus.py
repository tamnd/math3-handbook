"""N9, Chapter 6, fig:pwv-focus. A shell that runs to its center, at the times 1.5, 2.667 and 5.

u = ((r + t) G(r + t) + (r - t) G(r - t))/(2r) with G(s) = (1 - (|s| - 3)^2)_+^4 (ex:pwv-focus). The program checks the
values 1, 5.62, -0.75 and 0.1875 of the text, and the largest and smallest values that the vertical scales need.
"""

from mhb.figlib import FULL, figure


def g(s):
    return max(0.0, 1 - (abs(s) - 3) ** 2) ** 4


def u(r, t):
    r = max(r, 1e-4)
    return ((r + t) * g(r + t) + (r - t) * g(r - t)) / (2 * r)


assert abs(u(1.5, 1.5) - 1) < 1e-12 and f"{u(0, 2.667):.2f}" == "5.62" and f"{u(0, 3.414):.2f}" == "-5.96"
assert abs(u(2, 5) + 0.75) < 1e-12 and abs(u(8, 5) - 0.1875) < 1e-12
RS = [i / 100 for i in range(1000)]
RANGE = {t: (min(u(r, t) for r in RS), max(u(r, t) for r in RS)) for t in (1.5, 2.667, 5.0)}
assert [f"{a:.2f} {b:.2f}" for a, b in RANGE.values()] == ["0.00 1.01", "0.00 5.62", "-0.78 0.19"]

ALT = ("Three panels of u against r from 0 to 9.5. (a) At time 1.5 there are two humps, one of height 1 near r = 1.5 "
       "and one of height 0.33 near r = 4.5, and the dashed start is a hump of height 1 at r = 3. (b) Near the focus "
       "the value at r = 0 is 5.6 and falls to 0 at r = 1.3, and there is a small hump, 0.27 near r = 5.7. "
       "(c) After the focus there is a negative hump, -0.78 "
       "near r = 1.9, and a small positive one, 0.19 near r = 8.")


@figure("n9-pwv-focus", size=(FULL * 0.95, 1.8), panels=3, share=False, aspect="auto", alt=ALT)
def draw(*panels):
    parts = ((0, 1.2, [1], "$t = 1.5$"), (0, 6.2, [2, 4, 5.62], "$t = 2.667$"),
             (-0.9, 0.45, [-0.75, 0.19], "$t = 5$"))
    for c, t, (lo, hi, ticks, name) in zip(panels, RANGE, parts):
        c.axes(0, 9.6, lo, hi, xlabel="r", ylabel="", xticks=[2, 5, 8], yticks=ticks, over=0.05 * (hi - lo), zero="")
        if lo == 0 and hi < 2:
            c.function(g, 1.9, 4.1, n=120, color="muted", width=0.6, dash="dashed")
        c.function(lambda r, t=t: u(r, t), 0, 9.5, n=500, color="series1", width=1.2)
        c.caption = name
