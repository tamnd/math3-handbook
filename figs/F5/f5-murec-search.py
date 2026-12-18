"""F5, Chapter 4, fig:murec-search. Two searches, one that stops and one that waits for ever.

Above, mu y [(x + 1) -' (y + 1)^2 = 0] at x = 10: the values 10, 7, 2, 0 for y = 0, 1, 2, 3, so the search stops at 3,
the integer square root of 10. The program evaluates the term isqrt = Mu(sq) of examples/F5/mu (f5kit) and checks
the values of sq, the result and the least budget of 604 calls that the text states. Below, a function that is 2 at
y = 0, undefined at y = 1 and 0 at y = 2: the search waits at y = 1, and the minimization is undefined.
"""

from f5kit import M_ISQRT, M_SQ, least_budget, m_eval

from mhb.figlib import FULL, figure, tint

X = 10
VALS = [m_eval(M_SQ, [X, y], [10 ** 6]) for y in range(4)]
assert VALS == [10, 7, 2, 0] == [max(X + 1 - (y + 1) ** 2, 0) for y in range(4)]
assert least_budget(M_ISQRT, [X]) == (3, 604)
assert all(least_budget(M_ISQRT, [x])[0] == int(x ** 0.5) for x in range(30))

ALT = ("Two rows of cells. Above, for y = 0, 1, 2, 3 the values 10, 7, 2 and 0 of (x + 1) minus (y + 1) squared at "
       "x = 10; the cell 0 at y = 3 is shaded and an arrow says the search stops: the value is 3. Below, for y = 0, "
       "1, 2 the values 2, undefined, 0; the search stops at y = 1 and waits for ever, so the value is undefined "
       "although the function is 0 at y = 2.")


def row(c, y0, vals, label, stop, hit):
    cw = 0.62
    c.label((-0.15, y0 + 0.2), label, pos="left", size="footnotesize")
    for j, v in enumerate(vals):
        x = j * cw
        fill = tint("accent", 0.6) if j == hit else (tint("accent", 0.92) if j == stop else None)
        c.path([(x, y0), (x + cw, y0), (x + cw, y0 + 0.4), (x, y0 + 0.4)], closed=True, color="muted",
               width=0.5, fill=fill)
        c.label((x + cw / 2, y0 + 0.2), v, pos="center", size="footnotesize")
        c.label((x + cw / 2, y0 + 0.4), f"y = {j}", pos="above", size="scriptsize", color="muted")
    return cw


@figure("f5-murec-search", size=(FULL, 2.2), alt=ALT)
def search(c):
    c.view(-2.6, 5.6, -1.55, 1.25)
    cw = row(c, 0.45, [str(v) for v in VALS], r"(x + 1) \mathbin{\dot -} (y + 1)^2", None, 3)
    c.text((4 * cw + 0.2, 0.65), "the first 0: the search stops, the value is 3", pos="right", size="footnotesize",
           color="accent")
    row(c, -1.0, ["2", r"\uparrow", "0"], r"f(x, y)", 1, None)
    c.text((3 * cw + 0.2, -0.8), "the search waits at y = 1 for ever:", pos="right", size="footnotesize",
           color="accent")
    c.text((3 * cw + 0.2, -1.1), "the value is undefined, although f(x, 2) = 0", pos="right", size="footnotesize",
           color="accent")
