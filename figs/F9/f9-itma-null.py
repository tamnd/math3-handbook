"""F9, Chapter 9, fig:itma-null. Two conditions with the same finite list of intervals and different short rests."""

from mhb.figlib import FULL, figure, tint

EPS = 8.0
LIST = [(0.8, 3.3), (4.9, 6.5), (8.2, 9.1)]
REST_A = [(4.0, 4.5), (7.1, 7.4), (10.6, 10.75)]
REST_B = [(0.1, 0.35), (7.6, 7.85), (9.9, 10.35)]


def total(xs):
    return sum(b - a for a, b in xs)


L = total(LIST)
assert abs(L - 5.0) < 1e-9
assert total(REST_A) < (EPS - L) / 2 and total(REST_B) < (EPS - L) / 2       # the caption: shorter than half
ALL = sorted(LIST + REST_A + REST_B)
assert all(a[1] < b[0] for a, b in zip(ALL, ALL[1:])) and total(ALL) < EPS

ALT = ("Three horizontal lines with intervals. The first line has three long intervals and three short ones. The "
       "second line has the same three long intervals and three other short ones. The third line has all of them. "
       "Below is a bar of length epsilon. It is divided into the length l of the common list, the two short rests, "
       "and a free part.")


@figure("f9-itma-null", size=(FULL * 0.95, 2.35), alt=ALT)
def null(c):
    rows = [(0, r"p_\alpha", REST_A, []), (-0.95, r"p_\beta", [], REST_B), (-1.9, r"p_\alpha \cup p_\beta", REST_A, REST_B)]
    for y, name, ra, rb in rows:
        c.segment((-0.3, y), (11.2, y), color="muted", width=0.5)
        c.label((-0.45, y), name, pos="left", size="footnotesize")
        for a, b in LIST:
            c.polygon([(a, y - 0.16), (b, y - 0.16), (b, y + 0.16), (a, y + 0.16)], color="ink", width=0.7,
                      fill=tint("muted", 0.55))
        for a, b in ra + rb:
            c.polygon([(a, y - 0.16), (b, y - 0.16), (b, y + 0.16), (a, y + 0.16)], color="accent", width=0.7,
                      fill=tint("accent", 0.5 if (a, b) in ra else 0.85))
    y, x = -3.3, 0.8
    for w, name, fill in [(L, r"\ell", tint("muted", 0.55)), (total(REST_A), "", tint("accent", 0.5)),
                          (total(REST_B), "", tint("accent", 0.85))]:
        c.polygon([(x, y - 0.2), (x + w, y - 0.2), (x + w, y + 0.2), (x, y + 0.2)], color="ink", width=0.6, fill=fill)
        if name:
            c.label((x + w / 2, y), name, pos="center", size="footnotesize")
        x += w
    c.polygon([(x, y - 0.2), (0.8 + EPS, y - 0.2), (0.8 + EPS, y + 0.2), (x, y + 0.2)], color="ink", width=0.6)
    c.text(((x + 0.8 + EPS) / 2, y), "free", size="scriptsize")
    c.text((0.8 + L + 0.95, y + 0.24), "two rests", pos="above", size="scriptsize", color="accent")
    c.segment((0.8, y - 0.45), (0.8 + EPS, y - 0.45), color="muted", width=0.6, arrow="<->")
    c.label((0.8 + EPS / 2, y - 0.5), r"\varepsilon", pos="below", size="footnotesize")
