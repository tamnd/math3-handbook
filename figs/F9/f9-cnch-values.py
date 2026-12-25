"""F9, Chapter 6, fig:cnch-values. The cardinals up to aleph_{omega + 1} as values of the continuum."""

from mhb.figlib import FULL, figure

# name, place, reason why it is impossible (or None)
CARDINALS = [(r"\aleph_0", 0, "Cantor"), (r"\aleph_1", 1.2, None), (r"\aleph_2", 2.4, None), (r"\aleph_3", 3.6, None),
             (r"\aleph_4", 4.8, None), (r"\aleph_\omega", 7.2, "K\\\"onig"), (r"\aleph_{\omega + 1}", 8.4, None)]
assert [n for n, _, why in CARDINALS if why] == [r"\aleph_0", r"\aleph_\omega"]
assert all(p[1] < q[1] for p, q in zip(CARDINALS, CARDINALS[1:]))

ALT = ("A line with marks for the cardinals aleph_0, aleph_1, aleph_2, aleph_3, aleph_4, then dots, then aleph_omega "
       "and aleph_{omega + 1}. The marks of aleph_0 and aleph_omega are hollow and crossed out, with the names Cantor "
       "and Koenig below. All the other marks are full discs.")


@figure("f9-cnch-values", size=(FULL * 0.95, 1.1), alt=ALT)
def values(c):
    c.segment((0, 0), (5.35, 0), color="muted", width=0.7)
    c.label((6.0, 0), r"\cdots", pos="center", size="footnotesize", color="muted")
    c.segment((6.65, 0), (8.4, 0), color="muted", width=0.7)
    for name, x, why in CARDINALS:
        c.label((x, 0.22), name, pos="above", size="footnotesize", gap=3)
        if why is None:
            c.point((x, 0), r=3.4, color="accent")
        else:
            c.circle((x, 0), 0.14, color="ink", width=0.8, fill="white")
            s = 0.2
            c.segment((x - s, -s), (x + s, s), color="ink", width=0.8)
            c.text((x, -0.22), why, pos="below", size="scriptsize", gap=3)
