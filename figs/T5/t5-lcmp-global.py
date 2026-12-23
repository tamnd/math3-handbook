"""T5, Chapter 2, fig:lcmp-global. Q and F_2(t) with some of their completions and the residue fields.

The program checks that t^2 + t + 1 is the only irreducible polynomial of degree 2 over F_2, so that the places of
degree 1 and 2 of F_2(t) are t, t + 1, infinity and this one, and that q = 2^degree.
"""

from mhb.figlib import FULL, figure, tint

DEGREE_TWO = [(1, b, a) for a in range(2) for b in range(2) if a == 1 and (1 + b + a) % 2 == 1]
assert DEGREE_TWO == [(1, 1, 1)]
LEFT = [("2", r"\mathbb{Q}_2", "2"), ("3", r"\mathbb{Q}_3", "3"), ("5", r"\mathbb{Q}_5", "5"),
        ("7", r"\mathbb{Q}_7", "7"), ("", r"\vdots", ""), (r"\infty", r"\mathbb{R}", "")]
RIGHT = [("t", r"\mathbb{F}_2((t))", str(2 ** 1)), ("t + 1", r"\mathbb{F}_2((t + 1))", str(2 ** 1)),
         ("P", r"\mathbb{F}_4((P))", str(2 ** 2)), ("", r"\vdots", ""),
         (r"\infty", r"\mathbb{F}_2((\tfrac1t))", str(2 ** 1))]
assert [r[2] for r in RIGHT if r[2]] == ["2", "2", "4", "2"]
STEP = 0.88

ALT = ("Left, Q with lines to a column of fields: Q_2, Q_3, Q_5, Q_7, dots, and R. Beside the first four stand the "
       "numbers 2, 3, 5, 7. Right, F_2(t) with lines to the Laurent series fields over F_2 in t and in t + 1, over F_4 "
       "in P, dots, and over F_2 in 1/t. Beside them stand the numbers 2, 2, 4 and 2.")


@figure("t5-lcmp-global", size=(FULL, 2.55), aspect="equal", alt=ALT)
def plot(c):
    c.view(-0.7, 11.3, -3.15, 2.65)
    for x0, name, items, w in ((0.0, r"\mathbb{Q}", LEFT, 0.42), (6.1, r"\mathbb{F}_2(t)", RIGHT, 0.88)):
        top = STEP * (len(items) - 1) / 2
        x = x0 + 2.65 + w
        for i, (place, field, q) in enumerate(items):
            y = top - STEP * i
            if not place:
                c.label((x, y), field, pos="center", size="small", color="muted", gap=0)
                continue
            c.segment((x0 + 0.55, 0.12 * y), (x0 + 1.85, y), color="muted", width=0.7)
            c.label((x0 + 2.22, y), place, pos="center", size="scriptsize", color="muted", gap=0)
            c.rounded_rect(x - w, y - 0.34, x + w, y + 0.34, 0.1, color="accent" if q else "ink", width=0.8,
                           fill=tint("accent", 0.88) if q else "white")
            c.label((x, y), field, pos="center", size="footnotesize", gap=0)
            if q:
                c.label((x + w + 0.3, y), q, pos="center", size="footnotesize", gap=0)
        c.label((x0, 0), name, pos="center", size="", gap=0)
        c.text((x0 + 1.9, -2.95), "(a)" if x0 == 0 else "(b)", size="footnotesize", gap=0)
