"""S9, Chapter 8, fig:sint-chain. Simple interest in two steps: the principal times the rate gives the interest for
one year, and that times the number of years gives the interest for all the years. 2000 at 5 % for 4 years: 100 a
year, 400 in all."""

from mhb.figlib import FULL, figure, tint

W, H = 2.0, 0.8


def box(c, x, num, words, fill):
    c.polygon([(x, 0), (x + W, 0), (x + W, H), (x, H)], color="ink", width=0.8, fill=fill)
    c.label((x + W / 2, H / 2), num, pos="center", size="normalsize")
    for k, line in enumerate(words):
        c.text((x + W / 2, -0.3 - 0.38 * k), line, pos="center", size="small")


@figure("s9-sint-chain", size=(FULL, 1.5), alt="Three boxes joined by arrows: 2000, the principal; times 5 over 100 gives 100, the interest for 1 year; times 4 gives 400, the interest for 4 years.")
def chain(c):
    assert 2000 * 5 // 100 == 100 and 100 * 4 == 400
    xs = (0, 4.2, 8.4)
    box(c, xs[0], "2000", ["principal"], tint("muted", 0.8))
    box(c, xs[1], "100", ["interest", "for 1 year"], tint("accent", 0.6))
    box(c, xs[2], "400", ["interest", "for 4 years"], tint("accent", 0.6))
    for a, b, t in ((xs[0], xs[1], r"\times \tfrac{5}{100}"), (xs[1], xs[2], r"\times 4")):
        c.path([(a + W + 0.15, H / 2), (b - 0.15, H / 2)], color="accent", width=0.9, arrow="->")
        c.label(((a + W + b) / 2, H / 2), t, pos="above", gap=4.0, color="accent")
