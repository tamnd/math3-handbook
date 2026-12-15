"""S20, Chapter 5, fig:gsm-present (04-gsm-loans.md).

A time line from year 0 to 5 at 6 % a year. A bar of 1000 stands at each of the years 1 to 5. Each payment is moved
back to year 0, where it shrinks to 1000 / 1.06^k: 943.40, 890.00, 839.62, 792.09, 747.26. These bars stand side
by side left of year 0, and an arrow goes over the time line from each payment to its present value. The present
values add up to 4212.36 = 1000 (1 - 1.06^-5) / 0.06 (Theorem gsm-present).
"""
from mhb.figlib import FULL, figure

i = 0.06
pv = [1000 / (1 + i) ** k for k in range(1, 6)]
assert [round(v, 2) for v in pv] == [943.40, 890.00, 839.62, 792.09, 747.26]
assert round(sum(pv), 2) == 4212.36 == round(1000 * (1 - (1 + i) ** -5) / i, 2)
H, X, B = 1.6, 1.5, 0.42  # height of 1000, width of one year, place of the present values


@figure("s20-gsm-present", size=(FULL * 0.95, 2.6), alt="A time line with years 0 to 5. Equal bars of 1000 stand at years 1 to 5. Five arrows go up from these bars, to the left over the line, and down to five shorter bars left of year 0, with heights 943.40, 890.00, 839.62, 792.09 and 747.26. Later payments become shorter bars further left.")
def present(c):
    c.path([(-5 * B - 0.4, 0), (5 * X + 0.6, 0)], color="ink", width=0.7, arrow="->")
    for k in range(6):
        c.tick((k * X, 0))
        c.label((k * X, 0), str(k), pos="below", size="footnotesize", gap=3)
    c.text((5 * X + 0.6, -0.3), "year", pos="below left", size="footnotesize")
    for k in range(1, 6):
        x = k * X
        c.region([(x - 0.18, 0), (x + 0.18, 0), (x + 0.18, H), (x - 0.18, H)], color="accent", k=0.8, edge="ink",
                 width=0.5)
        xb = -k * B + 0.1
        h = pv[k - 1] / 1000 * H
        c.region([(xb - 0.15, 0), (xb + 0.15, 0), (xb + 0.15, h), (xb - 0.15, h)], color="accent", k=0.45,
                 edge="ink", width=0.5)
        top = H + 0.2 * k
        c.path([(x, H), (x, top), (xb, top), (xb, h + 0.05)], color="muted", width=0.6, arrow="->")
        c.label((xb, 0), f"{pv[k - 1]:.2f}", pos=-90, size="tiny", gap=10 + 7 * (k % 2))
    c.label((X + 0.2, H / 2), "1000", pos="right", size="scriptsize")
    c.text((2.5 * X, H + 1.25), "each payment is divided by 1.06 for each year", size="scriptsize", color="muted")
