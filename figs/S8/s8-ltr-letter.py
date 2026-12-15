"""S8, Chapter 3, fig:ltr-swap, fig:ltr-order, fig:ltr-cups, fig:ltr-legs and fig:ltr-back.

fig:ltr-swap: the rule 3 x [n] + 1 with the letter on a card; the card n goes out and a card 100 goes in, and the
result is 3 x 100 + 1 = 301.
fig:ltr-order: the rule as two machines, x 3 then + 1, with n, 3n, 3n + 1 over the belts and 100, 300, 301 under.
fig:ltr-cups: (a) 3 cups marked n and 1 counter; (b) each cup with 2 counters: 7; (c) each cup with 5: 16.
fig:ltr-legs: 1, 2 and 3 tables with 4, 8 and 12 legs.
fig:ltr-back: the list 7, 10, 13, 16 on a number line with hops of 3, and a dashed hop back from 7 to 4 (step 0).

Method: the numbers come from the rules 3 n + 1, 4 t and 3 n + 4; the code checks them.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import counter, jumps, kid, machine

from s8kit_ltr import card, check, cup, table_legs

check("step 100", 3 * 100 + 1, 301)


@figure("s8-ltr-swap", size=(4.6, 1.9))
def swap(c):
    kid(c)
    x = 1.1
    c.label((x - 0.38, 0), r"3 \times", pos="left", size="large")
    card(c, (x, 0), "n", w=0.7, h=0.6)
    c.label((x + 0.38, 0), "+ 1", pos="right", size="large")
    c.label((x + 0.8, 0), r"= 3 \times 100 + 1 = 301", pos="right", size="large")
    # the card 100 comes in from above, and the card n goes out to the left
    card(c, (x, 1.25), "100", w=0.8, h=0.6)
    c.arrow((x, 0.92), (x, 0.36), width=0.8, color="accent")
    card(c, (x - 1.0, 1.25), "n", w=0.7, h=0.6, dash="dashed")
    c.arrow((x - 0.3, 0.32), (x - 0.85, 0.9), width=0.6, color="muted")


@figure("s8-ltr-order", size=(FULL, 1.7))
def order(c):
    kid(c)
    machine(c, [r"\times 3", "+ 1"], ["n", "3n", "3n + 1"], under=["100", "300", "301"], w=1.2, gap=1.25)


@figure("s8-ltr-cups", size=(FULL, 1.9), panels=3, ratios=(1.1, 1, 1))
def cups(a, b, d):
    for cv, n, cap in ((a, None, r"$3n + 1$"), (b, 2, r"$n = 2$: 7"), (d, 5, r"$n = 5$: 16")):
        kid(cv)
        total = 0
        for i in range(3):
            if n is None:
                cup(cv, i * 1.05, 0, letter="n")
            else:
                cup(cv, i * 1.05, 0, counters=n)
                total += n
        counter(cv, (3 * 1.05 - 0.15, 0.2), r=0.13)
        total += 1
        if n is not None:
            check(f"counters with n = {n}", total, 3 * n + 1)
        cv.caption = cap


@figure("s8-ltr-legs", size=(FULL, 1.8))
def legs(c):
    kid(c)
    x = 0.0
    for t in (1, 2, 3):
        got = 0
        for k in range(t):
            got += table_legs(c, x + k * 1.35, 0)
        check(f"legs of {t} tables", got, 4 * t)
        mid = x + (t * 1.35 - 0.45) / 2
        c.text((mid, -0.12), f"{t} table" + ("s" if t > 1 else "") + f": {got} legs", pos="below",
               size="normalsize")
        x += t * 1.35 + 0.35


@figure("s8-ltr-back", size=(FULL, 1.6))
def back(c):
    kid(c)
    u = 0.28
    c.number_line(0, 17 * u, step=u, labels=False, size="normalsize")
    for v in range(0, 18):
        if v in (0, 4, 7, 10, 13, 16):
            c.label((v * u, 0), str(v), pos="below", size="normalsize", gap=3)
    stops = [7, 10, 13, 16]
    for k, v in enumerate(stops):
        check(f"step {k + 1}", 3 * (k + 1) + 4, v)
        c.point((v * u, 0), r=2.4, color="accent")
    jumps(c, [v * u for v in stops], labels=["+3"] * 3, height=0.5)
    jumps(c, [7 * u, 4 * u], labels=["-3"], height=0.5, below=True, color="muted")
    c.point((4 * u, 0), r=2.4, hollow=True)
    c.text((4 * u, 0.12), "step 0", pos="above", size="normalsize")
