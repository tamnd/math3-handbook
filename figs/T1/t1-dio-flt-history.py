"""T1, Chapter 9, fig:dio-flt-history. A time line of Fermat's last theorem, not drawn to scale.

The dates: Fermat's note in his copy of Diophantus, about 1637, printed by his son in 1670 (Weil, Number Theory, 1984);
Euler's Algebra with the case n = 3, 1770; Dirichlet and Legendre, n = 5, 1825; Lame, n = 7, 1839; Kummer's regular
primes, Journal fur die reine und angewandte Mathematik 40 (1850); Wiles's lectures in Cambridge, June 1993; the papers
of Wiles and of Taylor and Wiles, Annals of Mathematics 141 (1995).
"""

from mhb.figlib import FULL, figure

EVENTS = [
    ("c. 1637", "Fermat's", "margin note"),
    ("1670", "note printed", "by his son"),
    ("1770", "Euler:", "n = 3"),
    ("1825", "Dirichlet, Legendre:", "n = 5"),
    ("1839", "Lamé:", "n = 7"),
    ("1850", "Kummer:", "regular primes"),
    ("1993", "Wiles's", "lectures"),
    ("1995", "Wiles; Taylor", "and Wiles"),
]
YEARS = [1637, 1670, 1770, 1825, 1839, 1850, 1993, 1995]
assert YEARS == sorted(YEARS) and len(YEARS) == len(EVENTS)

ALT = ("A horizontal time line with eight evenly spaced marks, not to scale: about 1637, Fermat's margin note; 1670, "
       "the note printed by his son; 1770, Euler's case n = 3; 1825, Dirichlet and Legendre, n = 5; 1839, Lamé, "
       "n = 7; 1850, Kummer's regular primes; 1993, Wiles's lectures; 1995, the papers of Wiles and of Taylor and "
       "Wiles.")


@figure("t1-dio-flt-history", size=(FULL, 1.5), aspect="auto", alt=ALT)
def plot(c):
    n = len(EVENTS)
    c.view(-0.6, n - 0.4, -1.25, 1.25)
    c.segment((-0.5, 0), (n - 0.5, 0), color="muted", width=0.8)
    for i, (year, a, b) in enumerate(EVENTS):
        up = i % 2 == 0
        s = 1 if up else -1
        c.segment((i, 0), (i, 0.25 * s), color="muted", width=0.6)
        c.point((i, 0), color="accent", r=1.4)
        c.text((i, -0.18 * s), year, pos="below" if up else "above", size="scriptsize", color="accent")
        c.text((i, 0.62 if up else -0.3), a, pos="above" if up else "below", size="scriptsize")
        c.text((i, 0.3 if up else -0.62), b, pos="above" if up else "below", size="scriptsize")
