"""T5, Chapter 2, fig:lcmp-global. Q and F_2(t) with some of their completions and the residue fields.

The program checks that t^2 + t + 1 is the only irreducible polynomial of degree 2 over F_2, so that the places of
degree 1 and 2 of F_2(t) are t, t + 1, infinity and this one, and that q = 2^degree.
"""

from math import cos, radians, sin

from mhb.figlib import FULL, figure, tint

DEGREE_TWO = [(1, b, a) for a in range(2) for b in range(2) if a == 1 and (1 + b + a) % 2 == 1]
assert DEGREE_TWO == [(1, 1, 1)]
LEFT = [(150, "2", r"\mathbb{Q}_2", "2"), (90, "3", r"\mathbb{Q}_3", "3"), (30, "5", r"\mathbb{Q}_5", "5"),
        (-30, "7", r"\mathbb{Q}_7", "7"), (-90, "", r"\cdots", ""), (-150, r"\infty", r"\mathbb{R}", "")]
RIGHT = [(150, "t", r"\mathbb{F}_2((t))", str(2 ** 1)), (30, "t + 1", r"\mathbb{F}_2((t + 1))", str(2 ** 1)),
         (-30, r"\infty", r"\mathbb{F}_2((\tfrac1t))", str(2 ** 1)), (-90, "", r"\cdots", ""),
         (-150, "P", r"\mathbb{F}_4((P))", str(2 ** 2))]
assert [r[3] for r in RIGHT if r[3]] == ["2", "2", "2", "4"]

ALT = ("Left, Q in the middle with lines to Q_2, Q_3, Q_5, Q_7, to dots, and to R. The numbers 2, 3, 5, 7 stand under "
       "the first four. Right, F_2(t) with lines to the Laurent series fields in t, t + 1 and 1/t over F_2, with 2 "
       "under each, to a field over F_4 for P with 4 under it, and to dots.")


@figure("t5-lcmp-global", size=(FULL, 2.7), aspect="equal", alt=ALT)
def plot(c):
    c.view(-3.0, 9.3, -3.3, 2.75)
    for x0, name, items in ((0.0, r"\mathbb{Q}", LEFT), (6.2, r"\mathbb{F}_2(t)", RIGHT)):
        for ang, place, field, q in items:
            u = (cos(radians(ang)), sin(radians(ang)))
            r = 1.95
            x, y = x0 + r * 1.08 * u[0], r * u[1]
            if not place:
                c.label((x, y + 0.35), field, pos="center", size="small", color="muted", gap=0)
                continue
            c.segment((x0 + 0.62 * u[0], 0.62 * u[1]), (x0 + 1.32 * u[0], 1.32 * u[1]), color="muted", width=0.7)
            off = 0.27
            c.label((x0 + 0.97 * u[0] - off * u[1] * (1 if u[0] >= -0.01 else -1),
                     0.97 * u[1] + off * abs(u[0])), place, pos="center", size="scriptsize", color="muted", gap=0)
            w = 0.42 if x0 == 0 else 0.88
            c.rounded_rect(x - w, y - 0.36, x + w, y + 0.36, 0.1, color="accent" if q else "ink", width=0.8,
                           fill=tint("accent", 0.88) if q else "white")
            c.label((x, y), field, pos="center", size="footnotesize", gap=0)
            if q:
                c.label((x, y - 0.6), q, pos="center", size="scriptsize", gap=0)
        c.label((x0, 0), name, pos="center", size="", gap=0)
    c.text((0, -3.1), "(a)", size="footnotesize", gap=0)
    c.text((6.2, -3.1), "(b)", size="footnotesize", gap=0)
