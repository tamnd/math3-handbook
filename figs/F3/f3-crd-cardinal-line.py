"""F3, Chapter 6, fig:crd-cardinal-line. The ordinals on a line, with the initial ordinals omega, omega_1 and omega_2
marked.

The program places the finite ordinals, then omega and some countable ordinals after it, then omega_1 and some
ordinals of size aleph_1, then omega_2. It checks that the marked initial ordinals are in increasing order.
"""

from mhb.figlib import FULL, figure

FIN = [(0.25 * n, str(n)) for n in range(4)]
COUNT = [(1.6, r"\omega"), (2.1, r"\omega + 1"), (2.8, r"\omega \cdot 2"), (3.5, r"\omega^2"), (4.2, r"\omega^\omega")]
UNC = [(5.6, r"\omega_1"), (6.4, r"\omega_1 + 1"), (7.3, r"\omega_1 \cdot 2")]
INITIAL = [(1.6, r"\omega"), (5.6, r"\omega_1"), (8.6, r"\omega_2")]
assert [x for x, _ in INITIAL] == sorted(x for x, _ in INITIAL)
assert all(x in [p for p, _ in FIN + COUNT + UNC] or x == 8.6 for x, _ in INITIAL)

ALT = ("A horizontal line of ordinals. On the left the finite ordinals 0, 1, 2, 3. Then omega, omega + 1, omega times 2, "
       "omega squared and omega to the omega, all countable. Then omega_1, omega_1 + 1 and omega_1 times 2, and then "
       "omega_2. The three initial ordinals omega, omega_1 and omega_2 are drawn as rings in the accent colour, with the "
       "cardinals aleph_0, aleph_1 and aleph_2 under them. Braces mark the countable ordinals and the ordinals of size "
       "aleph_1.")


@figure("f3-crd-cardinal-line", size=(FULL, 1.5), alt=ALT)
def cardinal_line(c):
    c.path([(0, 0), (9.2, 0)], width=0.5)
    for x, s in FIN + COUNT + UNC:
        c.point((x, 0), r=1.4)
        c.label((x, 0), s, pos="above", size="footnotesize")
    for x, s in [(1.2, r"\cdots"), (4.9, r"\cdots"), (8.0, r"\cdots")]:
        c.label((x, 0.0), s, pos="above", size="footnotesize")
    for (x, s), a in zip(INITIAL, [r"\aleph_0", r"\aleph_1", r"\aleph_2"]):
        c.point((x, 0), color="accent", hollow=True, r=2.6)
        c.label((x, 0), a, pos="below", color="accent", size="small", gap=4)
    c.label((8.6, 0), r"\omega_2", pos="above", size="footnotesize")
    c.brace((5.3, -0.55), (1.6, -0.55), r"|\alpha| = \aleph_0", size="footnotesize")
    c.brace((8.4, -0.55), (5.6, -0.55), r"|\alpha| = \aleph_1", size="footnotesize")
